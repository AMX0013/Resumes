#!/usr/bin/env python3
"""
Lint resume bullets against the impact-bullets framework rules:
- Pattern A: <solved use case> by <building tech piece>, creating <impact>
- Pattern B: <Lead/Built/Designed verb> <tech piece> to solve <what>, creating <impact>
- Pattern C: <Created impact> by <building tech piece> that <solved what>
- Length: 150 - 330 chars per bullet
- Banned words / weak verbs
- Pattern rotation: never more than 2 in a row of the same pattern
"""

import re
import sys
import argparse
import html

BANNED_WORDS = [
    # Weak filler
    "responsible for", "worked on", "helped", "assisted", "various",
    "leveraged", "utilized", "participated in", "contributed to",
    # Tone violations: No Blame / Banned Phrases
    "consultancy trap", "tactical ui degradation", "attention rot",
    "pip transfer", "ship-break-fix", "offshore", "phantom solve",
    "vanity metric", "(processing)", "tech lead",
    # Tone violations: No Sycophancy / Hollow Hype
    "world-class", "game-changing", "visionary", "rockstar"
]

APPROVED_START_VERBS = [
    "led", "built", "designed", "architected", "shipped", "owned",
    "mentored", "standardized", "extended", "delivered", "engineered",
    "accelerated", "eliminated", "prevented", "automated", "cut", "reduced",
    "guaranteed", "scaled", "isolated", "optimized", "wrote", "stopped",
    "hardened", "crafted", "served", "developed", "buffered", "routed",
    "tuned", "decomposed"
]

def guess_pattern(text):
    text_lower = text.lower().strip()
    
    # Impact / outcome markers
    impact_markers = [
        ", creating ", ", driving ", ", establishing ", ", yielding ",
        ", cutting ", ", slashing ", ", dropping ", ", eliminating ",
        ", blocking ", ", preventing ", ", isolating ", ", absorbing ",
        ", allowing ", ", enforcing ", "—", " -- ", "; "
    ]
    has_impact = any(m in text_lower for m in impact_markers)
    has_by = " by " in text_lower
    has_that = " that " in text_lower
    
    # Pattern C: Outcome / impact first (e.g., "Zero...", "Cut...", "Stopped...", "Eliminated...")
    if text_lower.startswith(("zero ", "cut ", "end-to-end ", "real-time ", "stopped ", "eliminated ")):
        if has_by or "—" in text or ";" in text or has_that:
            return "C"
    
    first_word = text_lower.split()[0].rstrip(":,;")
    
    # Pattern B: [Built/Designed/Served/...] [system/piece] to [solve/do], [impact]
    if first_word in ["built", "designed", "architected", "engineered", "shipped", "standardized", "integrated", "extended", "deployed", "served", "crafted", "developed", "routed", "tuned", "decomposed"]:
        if " to " in text_lower or "—" in text or ";" in text:
            return "B"
        if has_impact:
            return "B"
            
    # Pattern A: [Action verb] [problem] by [mechanism], [impact]
    if has_by or has_impact:
        return "A"
        
    if has_by and has_that:
        return "C"
        
    return "Human-Engineering"

def audit_bullet(bullet, idx):
    issues = []
    text = bullet.strip()
    char_len = len(text)
    
    if char_len < 150:
        issues.append(f"Too short ({char_len} chars < 150)")
    elif char_len > 330:
        issues.append(f"Too long ({char_len} chars > 330)")
        
    text_lower = text.lower()
    for banned in BANNED_WORDS:
        if banned in text_lower:
            issues.append(f"Contains banned phrase '{banned}'")
            
    pattern = guess_pattern(text)
    if pattern == "Unknown":
        issues.append("Could not match Pattern A, B, or C cleanly")
        
    return pattern, issues, char_len

def lint_file(file_path, max_chars=None):
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    # extract li tags or markdown bullets
    bullets = []
    if "<li" in content:
        raw_bullets = re.findall(r"<li>(.*?)</li>", content, re.DOTALL)
        for b in raw_bullets:
            clean = " ".join(re.sub(r"<[^>]+>", "", html.unescape(b)).split())
            if clean:
                bullets.append(clean)
    else:
        for line in content.splitlines():
            line = line.strip()
            if line.startswith(("- ", "* ", "• ")):
                bullets.append(line[2:].strip())

    print(f"Auditing {len(bullets)} bullets in {file_path}...\n")
    patterns = []
    total_issues = 0
    total_chars = sum(len(b) for b in bullets)

    for i, b in enumerate(bullets):
        pat, issues, l = audit_bullet(b, i)
        patterns.append(pat)
        status = "OK" if not issues else "FAIL"
        print(f"[{i+1}] [{pat}] ({l} chars) - {status}")
        print(f"    \"{b}\"")
        if issues:
            total_issues += len(issues)
            for iss in issues:
                print(f"    * {iss}")
        print()

    # Rotation check: never >2 same in a row
    for i in range(len(patterns) - 2):
        if patterns[i] != "Unknown" and patterns[i] == patterns[i+1] == patterns[i+2]:
            print(f"ROTATION VIOLATION at bullets {i+1}-{i+3}: Pattern {patterns[i]} repeated 3 times!")
            total_issues += 1

    counts = {p: patterns.count(p) for p in set(patterns)}
    print("=" * 60)
    print("Pattern distribution:", counts)
    print(f"Total bullets: {len(bullets)}, Total chars: {total_chars}")
    print(f"Total issues found: {total_issues}")
    print("=" * 60)
    return total_issues

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("file", help="HTML or Markdown file with bullets")
    parser.add_argument("--max-chars", type=int, help="Optional max characters budget")
    args = parser.parse_args()
    sys.exit(0 if lint_file(args.file, args.max_chars) == 0 else 1)
