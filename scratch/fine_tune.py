import re
import fitz
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
import pypdf
import os

with open('scratch/test_opt_0.html', 'r', encoding='utf-8') as f:
    base_html = f.read()

# Fine variations
variations = [
    # (font_size, line_height, section_mb, bullet_mb, page_margins, exp_mb)
    ("8.2pt", "1.23", "3.8px", "1.6px", "0.22in 0.30in 0.20in 0.30in", "3.2px"),
    ("8.2pt", "1.24", "3.8px", "1.6px", "0.22in 0.30in 0.20in 0.30in", "3.0px"),
    ("8.25pt", "1.23", "3.8px", "1.6px", "0.22in 0.30in 0.20in 0.30in", "3.0px"),
    ("8.2pt", "1.235", "4.0px", "1.6px", "0.22in 0.30in 0.20in 0.30in", "3.2px"),
    ("8.2pt", "1.23", "3.8px", "1.7px", "0.22in 0.30in 0.20in 0.30in", "3.2px"),
]

with sync_playwright() as p:
    browser = p.chromium.launch()
    for i, (fs, lh, smb, bmb, pm, emb) in enumerate(variations):
        custom_css = f'''
    @media print {{
      body {{
        padding: 0;
        max-width: 100%;
        font-size: {fs};
        line-height: {lh};
      }}

      .header {{
        margin-bottom: 3.5px;
        padding-bottom: 2px;
      }}

      h1 {{
        font-size: 15.5pt;
        margin-bottom: 1px;
      }}

      .title-subheading {{
        font-size: 8.8pt;
        margin-bottom: 2px;
      }}

      .contact-info {{
        font-size: 8pt;
        gap: 5px;
      }}

      h2 {{
        font-size: 9.4pt;
        margin-bottom: 1.5px;
        padding-bottom: 1px;
      }}

      section {{
        margin-bottom: {smb};
      }}

      .summary-text {{
        font-size: 8.2pt;
        line-height: {lh};
      }}

      .skills-block {{
        gap: 1.5px;
      }}

      .skills-item {{
        font-size: 8.1pt;
        line-height: {lh};
      }}

      .experience-item {{
        margin-bottom: {emb};
        page-break-inside: avoid;
      }}

      .job-header {{
        margin-bottom: 0.5px;
      }}

      .job-title-company {{
        font-size: 8.7pt;
      }}

      .job-dates {{
        font-size: 8.1pt;
      }}

      ul.bullet-list {{
        padding-left: 13px;
      }}

      ul.bullet-list li {{
        font-size: {fs};
        margin-bottom: {bmb};
        line-height: {lh};
      }}

      .education-item {{
        margin-bottom: 1px;
      }}

      .degree, .school {{
        font-size: 8.7pt;
      }}

      .coursework {{
        font-size: 8.0pt;
        line-height: {lh};
      }}

      @page {{
        size: letter;
        margin: {pm};
      }}
    }}
        '''
        cur_html = re.sub(r'@media print \{.*?@page \{.*?\}\s*\}', custom_css, base_html, flags=re.DOTALL)
        test_html_path = os.path.abspath(f'scratch/fine_{i}.html')
        test_pdf_path = os.path.abspath(f'scratch/fine_{i}.pdf')
        with open(test_html_path, 'w', encoding='utf-8') as f:
            f.write(cur_html)

        page = browser.new_page()
        page.goto(f'file:///{test_html_path}', wait_until='networkidle')
        pdf_bytes = page.pdf(format='Letter', prefer_css_page_size=True)
        with open(test_pdf_path, 'wb') as f:
            f.write(pdf_bytes)
        page.close()

        reader = pypdf.PdfReader(test_pdf_path)
        num_pages = len(reader.pages)

        doc = fitz.open(test_pdf_path)
        pix = doc[0].get_pixmap(dpi=150)
        img = Image.frombytes('RGB', [pix.width, pix.height], pix.samples).convert('L')
        arr = np.array(img)
        content_rows = np.where(arr < 240)[0]
        chin_px = arr.shape[0] - content_rows[-1]
        chin_pct = (chin_px / arr.shape[0]) * 100
        print(f'Fine {i}: pages={num_pages}, chin={chin_px}px ({chin_pct:.1f}%), font={fs}, lh={lh}, smb={smb}, bmb={bmb}, emb={emb}')

    browser.close()
