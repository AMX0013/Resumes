"""Read one-time verification codes from the candidate's Gmail over IMAP, for application portals that email a code.

Setup, once: turn on 2-Step Verification for the Google account, create an app password for Mail, and store it as the
Windows user variable GMAIL_APP_PASSWORD. The address defaults to the candidate's professional email; GMAIL_ADDRESS overrides it.

Matching, in order, for a message to count:
  1. It arrived after the time the code was requested (IMAP INTERNALDATE, the server's clock, with a small allowance).
  2. It mentions the company the application is for, in its sender, subject, or body. A code for another service is ignored.
  3. It reads like a verification message (verify, security code, passcode, one-time code).
The code is then the value near the word "code" that has the length and character set the form asked for. Read mail
is included, since a code is often opened before it is entered. Messages are read with BODY.PEEK and are not changed.
"""

import email
import imaplib
import os
import re
import time
from email.message import Message

GMAIL_ADDRESS = os.environ.get("GMAIL_ADDRESS", "amudheswaran.professional@gmail.com")
CLOCK_ALLOWANCE = 5  # seconds of slack on the request time
SEARCH_DAYS = 2
MESSAGES_PER_CHECK = 80
_WORD_NUMBERS = {"four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10}
_VERIFICATION_WORDS = re.compile(r"verif|security code|passcode|one[- ]time|confirm your", re.I)


class MailUnavailable(RuntimeError):
    """Mail cannot be read: no app password, or the server refused the login."""


def parse_code_spec(text: str) -> tuple[int, bool] | None:
    """The code length and whether letters are allowed, from the form's wording: '8-character', 'six-digit'."""
    match = re.search(r"\b(\d{1,2}|" + "|".join(_WORD_NUMBERS) + r")[- ]?(character|digit)s?\b", text, re.I)
    if not match:
        return None
    raw = match.group(1).lower()
    length = int(raw) if raw.isdigit() else _WORD_NUMBERS[raw]
    return length, match.group(2).lower() == "character"


def _text_of(message: Message) -> str:
    parts = message.walk() if message.is_multipart() else [message]
    texts = []
    for part in parts:
        if part.get_content_type() in ("text/plain", "text/html"):
            payload = part.get_payload(decode=True) or b""
            texts.append(payload.decode(part.get_content_charset() or "utf-8", errors="replace"))
    return re.sub(r"<[^>]+>", " ", " ".join(texts))


def _candidate_codes(text: str, length: int, alphanumeric: bool) -> list[str]:
    pattern = re.compile(rf"(?<![A-Za-z0-9])([A-Za-z0-9]{{{length}}})(?![A-Za-z0-9])")
    found = []
    for code in pattern.findall(text):
        if alphanumeric:
            if re.search(r"\d", code) and re.search(r"[A-Za-z]", code):
                found.append(code)
        elif code.isdigit():
            found.append(code)
    return found


def _code_from(text: str, length: int, alphanumeric: bool) -> str | None:
    # Preferred: a line that is only the code, as portals print it. Then the value stated next to the word "code".
    # Last: a single candidate of the right shape in the message.
    standalone = [
        code for code in re.findall(rf"^\s*([A-Za-z0-9]{{{length}}})\s*$", text, re.M)
        if code.isdigit() or alphanumeric
    ]
    if len(set(standalone)) == 1:
        return standalone[0]
    near = re.search(
        rf"(?:code|passcode)[^\n]{{0,120}}?(?<![A-Za-z0-9])([A-Za-z0-9]{{{length}}})(?![A-Za-z0-9])", text, re.I
    )
    if near and _candidate_codes(near.group(1), length, alphanumeric):
        return near.group(1)
    candidates = _candidate_codes(text, length, alphanumeric)
    return candidates[0] if len(set(candidates)) == 1 else None


def _arrived_at(data: list) -> float | None:
    metadata = data[0][0].decode("utf-8", errors="replace") if isinstance(data[0][0], bytes) else str(data[0][0])
    internal = imaplib.Internaldate2tuple(metadata.encode())
    return time.mktime(internal) if internal else None


def check_once(password: str, since: float, company: str, length: int, alphanumeric: bool) -> str | None:
    """One pass over recent mail. Returns the newest matching code, or None."""
    since_date = time.strftime("%d-%b-%Y", time.localtime(since - SEARCH_DAYS * 86400))
    with imaplib.IMAP4_SSL("imap.gmail.com", 993) as mail:
        try:
            mail.login(GMAIL_ADDRESS, password)
        except imaplib.IMAP4.error as error:
            raise MailUnavailable(f"Gmail refused the login: {error}") from None
        mail.select("INBOX", readonly=True)
        _, found = mail.search(None, "SINCE", since_date)
        # Headers first, for every message in the window: cheap, and it finds the right message however old it is.
        candidates = []
        for number in reversed(found[0].split()):
            _, data = mail.fetch(number, "(INTERNALDATE BODY.PEEK[HEADER.FIELDS (FROM SUBJECT)])")
            arrived = _arrived_at(data)
            if arrived is None or arrived < since - CLOCK_ALLOWANCE:
                continue
            header = email.message_from_bytes(data[0][1])
            head = f"{header.get('From', '')} {header.get('Subject', '')}".lower()
            if company and company.lower() not in head:
                continue
            if not _VERIFICATION_WORDS.search(str(header.get("Subject", ""))):
                continue
            candidates.append((arrived, number))
        # Then the body, newest first, only for the messages that matched.
        for _, number in sorted(candidates, reverse=True)[:MESSAGES_PER_CHECK]:
            _, data = mail.fetch(number, "(BODY.PEEK[])")
            text = _text_of(email.message_from_bytes(data[0][1]))
            code = _code_from(text, length, alphanumeric)
            if code:
                return code
    return None


def fetch_code(since: float, company: str = "", length: int = 6, alphanumeric: bool = False,
               timeout: float = 150, poll: float = 5) -> str | None:
    """The newest matching verification code that arrived after `since` (epoch seconds), waiting up to `timeout`."""
    password = os.environ.get("GMAIL_APP_PASSWORD")
    if not password:
        raise MailUnavailable("set the GMAIL_APP_PASSWORD environment variable to a Google app password")
    deadline = time.time() + timeout
    while time.time() < deadline:
        code = check_once(password, since, company, length, alphanumeric)
        if code:
            return code
        time.sleep(poll)
    return None
