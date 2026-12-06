import re

path = 'Resumes/4/ust-ai-engineer/AmudheswaranResume26_UST_AI.html'
with open(path, 'r', encoding='utf-8') as f:
    html = f.read()

# Add page-break-after: avoid to h2, and make JerseySTEM start page 2 cleanly
# In style:
replacement_css = '''
    h2 {
      font-size: 10.2pt;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.6px;
      color: #111827;
      border-bottom: 1.2px solid #9ca3af;
      padding-bottom: 2px;
      margin-bottom: 4px;
      page-break-after: avoid;
      break-after: avoid;
    }

    .page-break-marker {
      page-break-before: always;
      break-before: page;
    }
'''

html = re.sub(r'h2\s*\{[^}]+\}', replacement_css, html)

# Add class page-break-marker to JerseySTEM article
html = html.replace('<!-- JerseySTEM -->\n    <article class="experience-item">', '<!-- JerseySTEM -->\n    <article class="experience-item page-break-marker">')

with open(path, 'w', encoding='utf-8') as f:
    f.write(html)

print("Added clean page break before JerseySTEM")
