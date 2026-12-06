import fitz
import numpy as np
from PIL import Image
import sys
import os

sys.path.append('scripts')
from compile_pdf import compile_resume

html_file = 'Resumes/4/base/AmudheswaranResume26.html'
pdf_file = 'Resumes/4/base/AmudheswaranResume26.pdf'
png_file = 'scratch/preview_resume.png'

pages = compile_resume(html_file, pdf_file)
print('Pages generated:', pages)

doc = fitz.open(pdf_file)
page = doc[0]
pix = page.get_pixmap(dpi=150)
pix.save(png_file)

img = Image.open(png_file).convert('L')
arr = np.array(img)
content_rows = np.where(arr < 240)[0]
if len(content_rows) > 0:
    last_content_row = content_rows[-1]
    bottom_space_px = arr.shape[0] - last_content_row
    bottom_space_pct = (bottom_space_px / arr.shape[0]) * 100
    print(f'Total height: {arr.shape[0]}px, Last content row: {last_content_row}px')
    print(f'Bottom chin whitespace: {bottom_space_px}px ({bottom_space_pct:.1f}% of page)')
