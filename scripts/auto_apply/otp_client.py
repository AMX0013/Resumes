"""Verification codes for the apply engine, read from the job-apply service.

The service's mailbox monitor reads the candidate's inbox, keeps only verification messages, and stores each code. This
module asks the service for the next matching code and claims it by id, so a code is handed out to one caller only. The
engine never sees the mailbox itself. Each wait is a span; the trace context travels to the service, so the service's
side of the wait appears under the same trace. The code's value is never recorded.
"""

import json
import os
import re
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from telemetry import instruments, outgoing_headers, tracer

BASE = os.environ.get("JOB_APPLY_BASE", "http://127.0.0.1:8765").rstrip("/")
_WORD_NUMBERS = {"four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10}


class OtpUnavailable(RuntimeError):
    """The job-apply service cannot be reached, so no code can be read."""


def parse_code_spec(text: str) -> tuple[int, bool] | None:
    """The code length and whether letters are allowed, from the form's wording: '8-character', 'six-digit'."""
    match = re.search(r"\b(\d{1,2}|" + "|".join(_WORD_NUMBERS) + r")[- ]?(character|digit)s?\b", text, re.I)
    if not match:
        return None
    raw = match.group(1).lower()
    length = int(raw) if raw.isdigit() else _WORD_NUMBERS[raw]
    return length, match.group(2).lower() == "character"


def _request(method: str, path: str, timeout: float) -> object:
    headers = outgoing_headers({"accept": "application/json"})
    request = Request(BASE + path, method=method, headers=headers)
    with urlopen(request, timeout=timeout) as response:
        body = response.read()
    return json.loads(body) if body else None


NEXT_CODE = (
    "query NextCode($company: String, $provider: String, $length: Int!, $alnum: Boolean!, $since: Int, $wait: Int) {"
    " next_verification_code(company: $company, provider: $provider, length: $length, alnum: $alnum, since: $since, wait: $wait) { id } }"
)


def _next_code_id(query: dict, timeout: float) -> int | None:
    """The id of the next matching code, or None when none arrived in time.

    Asks the GraphQL endpoint. A service built before the endpoint answers 404 or 405, and the wait then goes to the route it
    replaced, so codes keep arriving under that service until it is restarted on this build. That route answers 404 when no
    code arrived, which the caller reads as a timeout.
    """
    variables = {
        "length": query["length"],
        "alnum": query["alnum"],
        "since": query["since"],
        "wait": query["wait"],
        "company": query.get("company"),
        "provider": query.get("provider"),
    }
    body = json.dumps({"query": NEXT_CODE, "variables": variables}).encode("utf-8")
    headers = outgoing_headers({"accept": "application/json", "content-type": "application/json"})
    request = Request(BASE + "/api/v1/graphql", data=body, method="POST", headers=headers)
    try:
        with urlopen(request, timeout=timeout) as response:
            reply = json.loads(response.read() or b"{}")
    except HTTPError as error:
        if error.code not in (404, 405):
            raise
        legacy = {**query, "alnum": str(query["alnum"]).lower()}
        found = _request("GET", "/api/v1/verification-codes/next?" + urlencode(legacy), timeout=timeout)
        return int(found["id"])
    if reply.get("errors"):
        raise OtpUnavailable(f"job-apply refused the code query: {reply['errors'][0].get('message', 'no message given')}")
    found = (reply.get("data") or {}).get("next_verification_code")
    return int(found["id"]) if found and found.get("id") is not None else None


def fetch_code(
    since: float,
    company: str = "",
    length: int = 8,
    alphanumeric: bool = True,
    timeout: float = 150,
    provider: str = "",
) -> str | None:
    """Wait for a code that arrived after `since` for this company and provider, then claim it.

    The service matches the code by its company key and provider, so two applications running at once cannot take each
    other's codes. Returns the code, or None when none arrives within the wait. Raises OtpUnavailable when the service
    cannot be reached. The code's value is returned to the caller and is never printed or recorded here.
    """
    wait = min(int(timeout), 120)
    query = {"length": length, "alnum": alphanumeric, "since": int(since), "wait": wait}
    if company:
        query["company"] = company
    if provider:
        query["provider"] = provider
    attributes = {
        "otp.company": company,
        "otp.provider": provider,
        "otp.length": length,
        "otp.alnum": alphanumeric,
        "otp.wait_seconds": wait,
    }
    with tracer().start_as_current_span("otp.fetch", attributes=attributes) as span:
        started = time.monotonic()
        outcome = "claimed"
        try:
            try:
                found_id = _next_code_id(query, timeout=timeout + 10)
            except HTTPError as error:
                if error.code == 404:
                    outcome = "timeout"
                    return None
                raise OtpUnavailable(f"job-apply answered {error.code} while waiting for a code") from error
            except URLError as error:
                raise OtpUnavailable(f"job-apply is not reachable at {BASE}: {error.reason}") from error
            if found_id is None:
                outcome = "timeout"
                return None
            try:
                claimed = _request("POST", f"/api/v1/verification-codes/{found_id}/claim", timeout=30)
            except HTTPError as error:
                if error.code == 409:
                    outcome = "claimed_elsewhere"
                    return None  # another caller claimed it first
                raise OtpUnavailable(f"job-apply answered {error.code} while claiming a code") from error
            except URLError as error:
                raise OtpUnavailable(f"job-apply is not reachable at {BASE}: {error.reason}") from error
            return str(claimed["code"])
        except OtpUnavailable:
            outcome = "unavailable"
            raise
        finally:
            elapsed = time.monotonic() - started
            span.set_attribute("otp.outcome", outcome)
            instruments()["code_wait_seconds"].record(elapsed, {"outcome": outcome})
