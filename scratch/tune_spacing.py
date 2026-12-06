import re
import fitz
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
import pypdf
import os

with open('Resumes/4/base/AmudheswaranResume26.html', 'r', encoding='utf-8') as f:
    base_html = f.read()

# Replace Siayn project block with the 2 rust bullets
old_siayn = '''    <div class="experience-item">
      <div class="job-header">
        <div class="job-title-company">
          <span class="role-title">Siayn</span> &mdash;
          <span class="company-name">Autonomous Browser Agent Runtime &amp; DOM Web Crawler (<a href="https://github.com/AMX0013/Siayn" target="_blank" rel="noopener noreferrer">GitHub</a>)</span>
        </div>
        <div class="job-dates">2026</div>
      </div>
      <ul class="bullet-list">
        <li>Engineered an autonomous agent runtime featuring headless browser crawling via CDP, parsing unstructured DOM interactions into clean structured schemas and DAG workflows to simulate and trace agent web navigation.</li>
      </ul>
    </div>'''

new_siayn = '''    <div class="experience-item">
      <div class="job-header">
        <div class="job-title-company">
          <span class="role-title">Siayn</span> &mdash;
          <span class="company-name">Autonomous Agent Runtime &amp; DAG Workflow Studio (<a href="https://github.com/AMX0013/Siayn" target="_blank" rel="noopener noreferrer">GitHub</a>)</span>
        </div>
        <div class="job-dates">Rust (Tokio, Axum), CDP, PostgreSQL (sqlx) &bull; 2026</div>
      </div>
      <ul class="bullet-list">
        <li>Architected a multithreaded DAG workflow orchestrator in Rust using Tokio, Axum, and sqlx (PostgreSQL), implementing topological sort, DFS cycle rejection, and heartbeat state recovery across concurrent worker threads.</li>
        <li>Eliminated slow autoregressive LLM round-trips by engineering a sandboxed CDP browser runtime in Rust paired with a local System-1 scoring engine, evaluating DOM action candidates in single-digit milliseconds.</li>
      </ul>
    </div>'''

if old_siayn in base_html:
    html_mod = base_html.replace(old_siayn, new_siayn)
else:
    print('Warning: old_siayn string not found exactly, check formatting')
    html_mod = base_html

# Let's test a few spacing configs
configs = [
    # (font_size, line_height, section_mb, bullet_mb, page_margins)
    ("8.2pt", "1.22", "3.5px", "1.5px", "0.22in 0.30in 0.20in 0.30in"),
    ("8.3pt", "1.24", "4.0px", "1.8px", "0.25in 0.32in 0.22in 0.32in"),
    ("8.3pt", "1.25", "4.5px", "2.0px", "0.26in 0.32in 0.24in 0.32in"),
    ("8.4pt", "1.26", "4.5px", "2.0px", "0.28in 0.35in 0.25in 0.35in"),
    ("8.4pt", "1.27", "5.0px", "2.2px", "0.28in 0.35in 0.25in 0.35in"),
]

with sync_playwright() as p:
    browser = p.chromium.launch()
    for i, (fs, lh, smb, bmb, pm) in enumerate(configs):
        # build custom css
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
        margin-bottom: 3px;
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
        # replace print css block
        cur_html = re.sub(r'@media print \{.*?@page \{.*?\}\s*\}', custom_css, html_mod, flags=re.DOTALL)
        test_html_path = os.path.abspath(f'scratch/test_opt_{i}.html')
        test_pdf_path = os.path.abspath(f'scratch/test_opt_{i}.pdf')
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

        # measure chin
        doc = fitz.open(test_pdf_path)
        pix = doc[0].get_pixmap(dpi=150)
        img = Image.frombytes('RGB', [pix.width, pix.height], pix.samples).convert('L')
        arr = np.array(img)
        content_rows = np.where(arr < 240)[0]
        chin_px = arr.shape[0] - content_rows[-1]
        chin_pct = (chin_px / arr.shape[0]) * 100
        print(f'Config {i}: pages={num_pages}, chin={chin_px}px ({chin_pct:.1f}%), font={fs}, lh={lh}, smb={smb}, bmb={bmb}, pm={pm}')

    browser.close()
