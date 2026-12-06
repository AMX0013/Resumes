#!/usr/bin/env python3
"""
Compile HTML resume to print-ready PDF using Playwright Chromium.
Ensures exact margins, letter format, and reports page count.
Handles locked file gracefully on Windows.
"""

import sys
import os
import time
import argparse
from playwright.sync_api import sync_playwright
import pypdf

def compile_resume(html_path, output_pdf_path=None, top="0.28in", bottom="0.25in", left="0.32in", right="0.32in"):
    html_path = os.path.abspath(html_path)
    if not os.path.exists(html_path):
        print(f"Error: {html_path} does not exist.")
        sys.exit(1)

    if not output_pdf_path:
        output_pdf_path = os.path.splitext(html_path)[0] + ".pdf"
    output_pdf_path = os.path.abspath(output_pdf_path)

    print(f"Compiling {html_path} -> {output_pdf_path}...")

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(f"file:///{html_path}", wait_until="networkidle")
        pdf_bytes = page.pdf(
            format="Letter",
            margin={"top": top, "bottom": bottom, "left": left, "right": right},
            print_background=True,
            prefer_css_page_size=True
        )
        browser.close()

    written = False
    for attempt in range(3):
        try:
            with open(output_pdf_path, "wb") as f:
                f.write(pdf_bytes)
            written = True
            break
        except PermissionError:
            time.sleep(0.5)

    if not written:
        alt_path = os.path.splitext(output_pdf_path)[0] + "_preview.pdf"
        with open(alt_path, "wb") as f:
            f.write(pdf_bytes)
        print(f"Notice: {output_pdf_path} is currently locked by a viewer.")
        print(f"Saved latest version to: {alt_path}")
        target_eval_path = alt_path
    else:
        target_eval_path = output_pdf_path

    reader = pypdf.PdfReader(target_eval_path)
    pages = len(reader.pages)
    print(f"Successfully generated PDF ({pages} pages): {target_eval_path}")
    return pages

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Compile HTML resume to PDF")
    parser.add_argument("html_file", help="Path to input HTML file")
    parser.add_argument("--out", "-o", help="Optional output PDF path")
    parser.add_argument("--top", default="0.28in", help="Top margin (default: 0.28in)")
    parser.add_argument("--bottom", default="0.25in", help="Bottom margin (default: 0.25in)")
    parser.add_argument("--left", default="0.32in", help="Left margin (default: 0.32in)")
    parser.add_argument("--right", default="0.32in", help="Right margin (default: 0.32in)")
    args = parser.parse_args()

    compile_resume(args.html_file, args.out, top=args.top, bottom=args.bottom, left=args.left, right=args.right)
