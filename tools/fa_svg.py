#!/usr/bin/env python3
"""Translate <text>/<title>/<desc> content of the illustrated SVGs into Persian.

Translation pairs live in translations/fa/svg/*.json as {relative_svg_path: [[en, fa], ...]}.
The script is idempotent: an entry already replaced (Persian present) is skipped, and a
missing English source is reported instead of silently dropped.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUB = ROOT / 'public'
MAP_DIR = ROOT / 'translations' / 'fa' / 'svg'

# Persian-capable font stack; DejaVu Sans has no Arabic-script coverage.
FONT_OLD = 'DejaVu Sans, sans-serif'
FONT_NEW = "Vazirmatn, Tahoma, 'Segoe UI', 'Noto Naskh Arabic', 'Iranian Sans', sans-serif"

TEXT_RE = re.compile(r'(<text\b[^>]*>)(.*?)(</text>)', re.S)
META_RE = re.compile(r'(<(?:title|desc)\b[^>]*>)(.*?)(</(?:title|desc)>)', re.S)
ASCII_WORD = re.compile(r'[A-Za-z]{3,}')
PERSIAN = re.compile(r'[\u0600-\u06FF]')
# A run of non-Persian characters (digits, operators, Latin words, spaces) is
# wrapped in U+2066 ISOLATE-START / U+2069 POP so that expressions such as
# "5 + 20 + 6 + 8 = 39" keep their own left-to-right reading inside an RTL line.
LTR_RUN = re.compile(r'([^\u0600-\u06FF\u200c]+)')
MATHISH = re.compile(r'[0-9A-Za-z+=×÷→±√<>²%/]')
LRI, PDI = '\u2066', '\u2069'


def isolate_ltr(text: str) -> str:
    text = text.replace(LRI, '').replace(PDI, '')

    def repl(m: re.Match) -> str:
        run = m.group(1)
        if MATHISH.search(run):
            return LRI + run + PDI
        return run

    return LTR_RUN.sub(repl, text)

# Latin text that is intentionally left as-is: product name, formulas, literal
# vocabulary words from an example, and abbreviations such as MoE/GLU.
ALLOW = {
    'MACHINE LEARNING SUPER LAB',
    'p = 1 / (1 + exp(\u2212score))',
    'P(word | server) = (count + 1) / (4 + V)',
    'starts', 'stops',
    '\u201cserver\u201d',
    'زمینهٔ کوتاه «server» است؛ شمارش\u200cهای آموزش سه بار «starts» و یک بار «stops» است.',
}
ALLOW_PREFIX = ('FOUNDATIONS /',)


def load_map() -> dict[str, dict[str, str]]:
    merged: dict[str, dict[str, str]] = {}
    for path in sorted(MAP_DIR.glob('*.json')):
        data = json.loads(path.read_text(encoding='utf-8'))
        for svg, pairs in data.items():
            table = merged.setdefault(svg, {})
            for en, fa in pairs:
                table[en] = fa
    return merged


def translate_file(rel: str, table: dict[str, str]) -> tuple[bool, list[str], list[str]]:
    path = PUB / rel
    src = path.read_text(encoding='utf-8')
    missing: list[str] = []
    used: set[str] = set()

    def sub(m: re.Match) -> str:
        body = m.group(2)
        if body in table:
            used.add(body)
            return m.group(1) + table[body] + m.group(3)
        return m.group(0)

    out = TEXT_RE.sub(sub, src)
    out = META_RE.sub(sub, out)

    def iso(m: re.Match) -> str:
        body = m.group(2)
        if PERSIAN.search(body):
            return m.group(1) + isolate_ltr(body) + m.group(3)
        return m.group(0)

    out = TEXT_RE.sub(iso, out)

    # Entity-escaped forms (e.g. "&gt;") are stored raw in the map, so also try the
    # HTML-unescaped text when the raw form did not match.
    if '&' in src:
        for en, fa in table.items():
            if en in used:
                continue
            esc = en.replace('&', '&amp;')
            if esc != en and esc in out:
                out = out.replace(esc, fa)
                used.add(en)

    flat = out.replace(LRI, '').replace(PDI, '')
    for en, fa in table.items():
        if en in used:
            continue
        if fa in flat:      # already translated by an earlier run
            continue
        missing.append(en)

    if FONT_OLD in out:
        out = out.replace(FONT_OLD, FONT_NEW)

    leftovers = sorted({
        m[1] for m in TEXT_RE.findall(out)
        if ASCII_WORD.search(m[1]) and not PERSIAN.search(m[1])
        and m[1] not in ALLOW and not m[1].startswith(ALLOW_PREFIX)
    })

    if out != src:
        path.write_text(out, encoding='utf-8')
        return True, missing, leftovers
    return False, missing, leftovers


def main() -> int:
    mapping = load_map()
    changed = 0
    problems = 0
    for rel, table in sorted(mapping.items()):
        if not (PUB / rel).exists():
            print(f'MISSING FILE {rel}')
            problems += 1
            continue
        wrote, missing, leftovers = translate_file(rel, table)
        changed += 1 if wrote else 0
        status = 'updated' if wrote else 'unchanged'
        print(f'{status:9s} {rel}  pairs={len(table)}')
        for m in missing:
            print(f'    not found: {m!r}')
            problems += 1
        if leftovers:
            print(f'    latin text left: {leftovers}')
    print(f'\nfiles matched: {len(mapping)}, updated: {changed}, problems: {problems}')
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
