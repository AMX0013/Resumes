"""Accepting terms and conditions on an application form.

Three layers, tried in order, and the first that clears the form stops the search.

1. Rules. Consent controls are found by their accessible names: a checkbox or switch whose label asks for agreement,
   consent or acceptance. A plain click is tried first. If the terms sit behind a link, the link is opened, read to the
   end (scrolled), accepted in place, and the candidate comes back to the form to tick the control.
2. Learned patterns. Wording that the LLM layer found to be a consent control or a terms link is saved in
   terms_learned.json and joins the rules on later runs, so the code's vocabulary grows from observation.
3. An LLM drives the page one step at a time. It sees a numbered list of the visible controls and picks one by index;
   code performs the click. It never types, and it never clicks a control that submits the application or sends
   marketing. Each case it resolves is saved as a fixture (terms_cases.json) with the link, so the tests can replay it.

Consent is accepted only for terms, conditions, agreements and processing consents. Newsletter and marketing boxes are
left alone.
"""

import asyncio
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from telemetry import instruments, say, tracer

HERE = Path(__file__).resolve().parent
LEARNED = HERE / "terms_learned.json"
# The cases the LLM layer resolved are kept with the tests, so a page that needed a driven acceptance is replayed later.
FIXTURES = HERE.parents[2] / "job-apply" / "tests" / "terms_cases.json"
MAX_DRIVEN_STEPS = 8

TERMS_NAME = re.compile(
    r"terms|conditions|agree|agreement|consent|accept|acknowledge|certif|i have read|read and understand|arbitration|"
    r"privacy|i understand",
    re.I,
)
TERMS_LINK = re.compile(r"terms|conditions|agreement|privacy|policy|arbitration|code of conduct", re.I)
NEVER_ACCEPT = re.compile(
    r"newsletter|marketing|promotional|subscribe|\bsms\b|text message|email me|updates from|receive (?:emails|updates|communications)",
    re.I,
)
ACCEPT_BUTTON = re.compile(r"^(i accept|accept|i agree|agree|accept and continue|accept all|i understand|continue|confirm)\b", re.I)
SUBMIT_LIKE = re.compile(r"submit|send application|apply now|send my application|\bapply\b", re.I)

# Every visible control, tagged with a stable index for this read of the page. A checkbox hidden behind its label is listed
# through the label's visibility, because many forms hide the input itself.
INVENTORY_JS = r"""() => {
  let n = 0;
  const out = [];
  const visible = el => {
    const r = el.getBoundingClientRect();
    const s = getComputedStyle(el);
    return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none';
  };
  const nameOf = el => {
    let text = el.getAttribute('aria-label') || '';
    if (!text && el.labels && el.labels.length) text = el.labels[0].innerText;
    if (!text) text = el.innerText || el.value || el.getAttribute('title') || '';
    if (!text && el.parentElement) text = el.parentElement.innerText || '';
    return text.replace(/\s+/g, ' ').trim().slice(0, 240);
  };
  const sel = 'input[type=checkbox], input[type=radio], [role=checkbox], [role=switch], button, [role=button], a[href], [role=link], [role=dialog]';
  for (const el of document.querySelectorAll(sel)) {
    const isBox = el.matches('input[type=checkbox], input[type=radio], [role=checkbox], [role=switch]');
    const shown = visible(el) || (isBox && el.labels && el.labels.length && visible(el.labels[0]));
    if (!shown) continue;
    el.setAttribute('data-tacc', String(n));
    const checked = isBox ? (el.checked === true || el.getAttribute('aria-checked') === 'true') : null;
    const role = el.getAttribute('role') || (el.tagName === 'INPUT' ? el.type : el.tagName.toLowerCase());
    out.push({
      index: n, tag: el.tagName.toLowerCase(), role: role, name: nameOf(el),
      href: el.getAttribute('href') || '', checked: checked,
      disabled: el.disabled === true || el.getAttribute('aria-disabled') === 'true',
    });
    n += 1;
    if (n >= 150) break;
  }
  return out;
}"""

# Scrolls every scrollable container and the window to the end, so a terms document is read to its last line.
SCROLL_TO_END_JS = r"""() => {
  for (const el of document.querySelectorAll('*')) {
    const s = getComputedStyle(el);
    if ((s.overflowY === 'auto' || s.overflowY === 'scroll') && el.scrollHeight > el.clientHeight + 4) {
      el.scrollTop = el.scrollHeight;
    }
  }
  window.scrollTo(0, document.body.scrollHeight);
  return true;
}"""

PAGE_TEXT_JS = r"""() => (document.body && document.body.innerText || '').replace(/\s+/g, ' ').slice(0, 900)"""


def _learned() -> dict[str, Any]:
    if LEARNED.exists():
        return json.loads(LEARNED.read_text(encoding="utf-8"))
    return {"consent_phrases": [], "link_phrases": []}


def _save_learned(data: dict[str, Any]) -> None:
    LEARNED.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def _is_consent(name: str, learned: dict[str, Any]) -> bool:
    lowered = name.lower()
    return bool(TERMS_NAME.search(name)) or any(phrase in lowered for phrase in learned["consent_phrases"])


def _is_terms_link(name: str, href: str, learned: dict[str, Any]) -> bool:
    lowered = name.lower()
    return bool(TERMS_LINK.search(name) or TERMS_LINK.search(href)) or any(p in lowered for p in learned["link_phrases"])


async def _inventory(page) -> list[dict[str, Any]]:
    return await page.evaluate(INVENTORY_JS)


def _pending_consent(items: list[dict[str, Any]], learned: dict[str, Any]) -> list[dict[str, Any]]:
    return [
        item for item in items
        if item["role"] in ("checkbox", "switch") and item["checked"] is False
        and _is_consent(item["name"], learned) and not NEVER_ACCEPT.search(item["name"])
    ]


async def _click(page, index: int) -> bool:
    locator = page.locator(f'[data-tacc="{index}"]')
    try:
        if await locator.evaluate("el => el.tagName === 'INPUT' && (el.type === 'checkbox' || el.type === 'radio')"):
            # Checkboxes are often visually hidden behind their label; the click still toggles the input.
            await locator.evaluate("el => el.click()")
        else:
            await locator.click(timeout=6000)
        return True
    except Exception as error:
        say(f"[terms] could not click control {index}: {type(error).__name__}")
        return False


async def _is_checked(page, index: int) -> bool:
    try:
        return bool(await page.locator(f'[data-tacc="{index}"]').evaluate(
            "el => el.checked === true || el.getAttribute('aria-checked') === 'true'"
        ))
    except Exception:
        return False


def _nearest_link(items: list[dict[str, Any]], box: dict[str, Any], learned: dict[str, Any]) -> dict[str, Any] | None:
    links = [i for i in items if i["tag"] == "a" and _is_terms_link(i["name"], i["href"], learned)]
    return min(links, key=lambda i: abs(i["index"] - box["index"])) if links else None


async def _settle(page) -> None:
    """Lets the page react to a click. A terms page often closes itself on Accept, which is not an error."""
    try:
        await page.wait_for_timeout(1200)
    except Exception:
        pass


async def _accept_on(page) -> bool:
    """Reads a terms page or dialog to its end, then clicks the accept control at the bottom of it."""
    await page.evaluate(SCROLL_TO_END_JS)
    await page.keyboard.press("End")
    await page.wait_for_timeout(600)
    items = await _inventory(page)
    candidates = [
        i for i in items
        if i["tag"] in ("button", "a") or i["role"] == "button"
        if ACCEPT_BUTTON.search(i["name"]) and not NEVER_ACCEPT.search(i["name"])
        and not SUBMIT_LIKE.search(i["name"]) and not i["disabled"]
    ]
    if not candidates:
        return False
    chosen = candidates[-1]
    if not await _click(page, chosen["index"]):
        return False
    await _settle(page)
    say(f"[terms] accepted {chosen['name'][:50]!r} at the end of the terms")
    return True


async def _open_and_accept(agent, link: dict[str, Any]) -> bool:
    """Opens a terms link. It may open a new tab or a dialog on this page. Accepts there, then returns to the form."""
    page, context = agent.page, agent.context
    before = len(context.pages)
    if not await _click(page, link["index"]):
        return False
    await page.wait_for_timeout(1500)
    target = page
    opened = len(context.pages) > before
    if opened:
        target = context.pages[-1]
        await target.wait_for_load_state("domcontentloaded")
    accepted = await _accept_on(target)
    if opened:
        try:
            await target.close()
        except Exception:
            pass
    await page.wait_for_timeout(800)
    return accepted


async def _rules(agent, items: list[dict[str, Any]], pending: list[dict[str, Any]], learned: dict[str, Any]) -> bool:
    changed = False
    for box in pending:
        if not box["disabled"] and await _click(agent.page, box["index"]) and await _is_checked(agent.page, box["index"]):
            say(f"[terms] ticked {box['name'][:60]!r}")
            changed = True
            continue
        link = _nearest_link(items, box, learned)
        if link is None:
            continue
        say(f"[terms] opening the terms behind {box['name'][:40]!r}: {link['name'][:50]!r}")
        if await _open_and_accept(agent, link):
            items = await _inventory(agent.page)
            current = next((i for i in items if i["name"] == box["name"] and i["role"] == box["role"]), None)
            if current is not None and await _click(agent.page, current["index"]) and await _is_checked(agent.page, current["index"]):
                say(f"[terms] ticked {box['name'][:60]!r} after reading the terms")
                changed = True
    return changed


def _describe(items: list[dict[str, Any]]) -> str:
    lines = []
    for item in items:
        checked = "" if item["checked"] is None else f" checked={item['checked']}"
        href = f" href={item['href'][:60]}" if item["href"] else ""
        lines.append(f"{item['index']} | {item['role'] or item['tag']} | {item['name'][:110]!r}{checked}{href}")
    return "\n".join(lines)


async def _driven(agent, learned: dict[str, Any]) -> bool:
    """The LLM layer. It chooses one control per step by index; code performs the click."""
    from system2 import decide_terms_step

    origin = agent.page
    page = origin
    history: list[dict[str, Any]] = []
    for step in range(1, MAX_DRIVEN_STEPS + 1):
        items = await _inventory(page)
        text = await page.evaluate(PAGE_TEXT_JS)
        decision = await asyncio.to_thread(decide_terms_step, _describe(items), text, history)
        if not decision or decision.get("action") in (None, "give_up"):
            say(f"[terms] step {step}: no step chosen; giving up")
            break
        action = decision["action"]
        if action == "done":
            break
        if action == "scroll_bottom":
            await page.evaluate(SCROLL_TO_END_JS)
            history.append({"action": "scroll_bottom"})
            continue
        index = decision.get("index")
        item = next((i for i in items if i["index"] == index), None)
        if item is None or SUBMIT_LIKE.search(item["name"]) or NEVER_ACCEPT.search(item["name"]):
            history.append({"action": "refused", "index": index})
            say(f"[terms] step {step}: refused control {index}")
            continue
        before = len(agent.context.pages)
        if not await _click(page, index):
            history.append({"action": "failed", "index": index})
            continue
        step_record = {"action": "click", "role": item["role"], "name": item["name"], "href": item["href"]}
        history.append(step_record)
        say(f"[terms] step {step}: clicked {item['role']} {item['name'][:50]!r} ({decision.get('why', '')[:60]})")
        await _settle(page)
        if len(agent.context.pages) > before:
            page = agent.context.pages[-1]
            await page.wait_for_load_state("domcontentloaded")
        if item["role"] in ("checkbox", "switch"):
            learned["consent_phrases"] = sorted(set(learned["consent_phrases"]) | {item["name"].lower()[:60]})
        elif item["tag"] == "a":
            learned["link_phrases"] = sorted(set(learned["link_phrases"]) | {item["name"].lower()[:60]})

    if page is not origin:
        try:
            await page.close()
        except Exception:
            pass
    return history


def _remember_case(url: str, history: list[dict[str, Any]]) -> None:
    cases = json.loads(FIXTURES.read_text(encoding="utf-8")) if FIXTURES.exists() else []
    if any(c["url"] == url for c in cases):
        return
    cases.append({
        "url": url,
        "steps": [h for h in history if h.get("action") in ("click", "scroll_bottom")],
        "learned_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "expect": "accepted",
    })
    FIXTURES.write_text(json.dumps(cases, ensure_ascii=False, indent=2), encoding="utf-8")


async def accept_terms(agent, run, force: bool = False) -> bool:
    """Accepts the terms and consents a form asks for. Returns True when it changed the page.

    With force, the LLM layer runs even when no consent control is visible. A portal that rejected the submit for its
    terms can hold a gate that the rules cannot see, such as a dialog that must be read and accepted first.
    """
    learned = _learned()
    with tracer().start_as_current_span(
        "terms.accept", attributes={"terms.url": agent.page.url, "terms.forced": force}
    ) as span:
        items = await _inventory(agent.page)
        pending = _pending_consent(items, learned)
        if not pending and not force:
            span.set_attribute("terms.layer", "none")
            return False

        changed = False
        if pending:
            changed = await _rules(agent, items, pending, learned)
            items = await _inventory(agent.page)
            if not _pending_consent(items, learned):
                span.set_attribute("terms.layer", "rules")
                instruments()["terms"].add(1, {"layer": "rules", "outcome": "accepted"})
                return True
            say("[terms] the rules did not clear the form; the LLM drives the page")

        history = await _driven(agent, learned)
        _save_learned(learned)
        items = await _inventory(agent.page)
        acted = changed or any(step.get("action") == "click" for step in history)
        still = [item["name"] for item in _pending_consent(items, learned)]
        span.set_attribute("terms.layer", "llm")
        if still:
            instruments()["terms"].add(1, {"layer": "llm", "outcome": "not_accepted"})
            run.unanswered.append(f"terms not accepted: {still[0][:80]}")
            return acted
        instruments()["terms"].add(1, {"layer": "llm", "outcome": "accepted"})
        if acted:
            _remember_case(agent.page.url, history)
        return acted
