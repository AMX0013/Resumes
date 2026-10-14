#!/usr/bin/env python3
"""
Compile HTML resume to print-ready PDF using Playwright Chromium.
Ensures exact margins, letter format, and reports page count.
"""

import sys
import os
import argparse
from playwright.sync_api import sync_playwright
import pypdf

def compile_resume(html_path, output_pdf_path=None):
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
        page.pdf(
            path=output_pdf_path,
            format="Letter",
            margin={"top": "0.4in", "bottom": "0.4in", "left": "0.45in", "right": "0.45in"},
            print_background=True
        )
        browser.close()

    reader = pypdf.PdfReader(output_pdf_path)
    pages = len(reader.pages)
    print(f"Successfully generated PDF ({pages} pages): {output_pdf_path}")
    return pages

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Compile HTML resume to PDF")
    parser.add_argument("html_file", help="Path to input HTML file")
    parser.add_argument("--out", "-o", help="Optional output PDF path")
    args = parser.parse_args()

    compile_resume(args.html_file, args.out)
