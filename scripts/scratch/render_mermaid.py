import asyncio
import sys
import pathlib
from playwright.async_api import async_playwright

html_template = """<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <script src="https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.min.js"></script>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            background-color: #0d1117;
            color: #c9d1d9;
            padding: 20px;
            margin: 0;
        }}
        .mermaid {{
            background: #161b22;
            border-radius: 8px;
            padding: 20px;
            border: 1px solid #30363d;
        }}
    </style>
</head>
<body>
    <div class="mermaid">
{mermaid_code}
    </div>
    <script>
        mermaid.initialize({{ 
            startOnLoad: true, 
            theme: 'dark',
            securityLevel: 'loose',
            flowchart: {{
                useMaxWidth: false,
                htmlLabels: true,
                curve: 'basis'
            }}
        }});
    </script>
</body>
</html>
"""

async def render(mermaid_file, output_png):
    with open(mermaid_file, 'r', encoding='utf-8') as f:
        code = f.read()
    
    html = html_template.format(mermaid_code=code)
    temp_path = pathlib.Path("temp_render.html").resolve()
    with open(temp_path, "w", encoding='utf-8') as f:
        f.write(html)
        
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": 1800, "height": 1400})
        await page.goto(temp_path.as_uri())
        # Wait for SVG to be rendered by mermaid
        await page.wait_for_selector("svg", timeout=10000)
        await page.wait_for_timeout(1000)
        await page.screenshot(path=output_png, full_page=True)
        await browser.close()
        print(f"Rendered successfully to {output_png}")

if __name__ == "__main__":
    asyncio.run(render("test_mermaid.mmd", "test_diagram.png"))
