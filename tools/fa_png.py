#!/usr/bin/env python3
"""Rasterise the translated illustration SVGs to PNG.

The SVG files are the source of truth. Browsers showing an SVG file use the
font stack written inside it, which is fine on a user's machine but not
guaranteed in every rasteriser, so this script inlines the SVG into a small HTML
page that declares the bundled Vazirmatn faces and screenshots it at 2x.

Usage: python3 tools/fa_png.py [relative/svg/path ...]
With no arguments the PNG counterparts that the course references are rebuilt.
"""
from __future__ import annotations

import asyncio
import sys
from pathlib import Path

from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parent.parent
PUB = ROOT / 'public'
DEFAULT = [
    'images/choose-a-starting-model.svg',
    'images/inference-and-training.svg',
    'images/language-model-families.svg',
]

HTML = """<!doctype html><meta charset="utf-8">
<style>
@font-face {{ font-family: 'Vazirmatn'; font-weight: 400;
  src: url('file://{fonts}/Vazirmatn-Regular.woff2') format('woff2'); }}
@font-face {{ font-family: 'Vazirmatn'; font-weight: 500;
  src: url('file://{fonts}/Vazirmatn-Medium.woff2') format('woff2'); }}
@font-face {{ font-family: 'Vazirmatn'; font-weight: 600;
  src: url('file://{fonts}/Vazirmatn-SemiBold.woff2') format('woff2'); }}
@font-face {{ font-family: 'Vazirmatn'; font-weight: 700;
  src: url('file://{fonts}/Vazirmatn-Bold.woff2') format('woff2'); }}
html,body{{margin:0;background:#0b1020}}
svg{{display:block;width:{width}px;height:auto}}
</style>
{svg}
"""


async def render(paths: list[str], scale: int = 2) -> None:
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        for rel in paths:
            src = PUB / rel
            svg = src.read_text(encoding='utf-8')
            width = 1120
            head = svg.split('viewBox="', 1)
            if len(head) == 2:
                try:
                    width = int(head[1].split()[2])
                except (IndexError, ValueError):
                    pass
            page = await browser.new_page(
                viewport={'width': width, 'height': 700}, device_scale_factor=scale)
            html = HTML.format(fonts=(PUB / 'fonts').as_posix(), svg=svg, width=width)
            tmp = ROOT / '.png-render.html'
            tmp.write_text(html, encoding='utf-8')
            await page.goto(tmp.as_uri())
            await page.wait_for_timeout(450)
            out = src.with_suffix('.png')
            await page.locator('svg').screenshot(path=str(out))
            await page.close()
            tmp.unlink()
            print(f'rendered {out.relative_to(ROOT)}  ({out.stat().st_size // 1024} KiB)')
        await browser.close()


if __name__ == '__main__':
    args = sys.argv[1:] or DEFAULT
    asyncio.run(render(args))
