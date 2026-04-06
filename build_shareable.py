#!/usr/bin/env python3
"""Combines three markdown deliverables into a single shareable HTML file."""

import markdown
import os

BASE = os.path.dirname(os.path.abspath(__file__))

files = [
    ("Section 1: R&D Kickoff Brief", "RnD_Kickoff_Brief.md"),
    ("Section 2: Competitive Landscape & Best Practices", "Competitive_Landscape_and_Best_Practices.md"),
    ("Section 3: Full Project Plan & POC Specifications", "ArcConnect_Dashboard_Project_Plan.md"),
]

sections_html = []
for title, fname in files:
    with open(os.path.join(BASE, fname), "r") as f:
        md_text = f.read()
    html = markdown.markdown(md_text, extensions=["tables", "fenced_code", "toc"])
    anchor = fname.replace(".md", "").replace(" ", "-").lower()
    sections_html.append((title, anchor, html))

toc_items = ""
for title, anchor, _ in sections_html:
    toc_items += f'<li><a href="#{anchor}">{title}</a></li>\n'

body_sections = ""
for title, anchor, html in sections_html:
    body_sections += f'''
    <section id="{anchor}" class="document-section">
      <div class="section-divider"></div>
      {html}
    </section>
    '''

full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Arc Connect Provider Dashboard — R&D Package</title>
<style>
  :root {{
    --green: #4CAF50;
    --green-light: #E8F5E9;
    --blue: #1976D2;
    --blue-light: #E3F2FD;
    --orange: #F57C00;
    --orange-light: #FFF3E0;
    --red: #D32F2F;
    --red-light: #FFEBEE;
    --gray-50: #FAFAFA;
    --gray-100: #F5F5F5;
    --gray-200: #EEEEEE;
    --gray-300: #E0E0E0;
    --gray-600: #757575;
    --gray-800: #424242;
    --gray-900: #212121;
  }}

  * {{ box-sizing: border-box; margin: 0; padding: 0; }}

  body {{
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
    line-height: 1.7;
    color: var(--gray-900);
    background: #fff;
    max-width: 960px;
    margin: 0 auto;
    padding: 40px 32px;
    font-size: 15px;
  }}

  /* Cover Page */
  .cover {{
    text-align: center;
    padding: 80px 20px 60px;
    margin-bottom: 40px;
    border-bottom: 3px solid var(--green);
    page-break-after: always;
  }}
  .cover h1 {{
    font-size: 36px;
    color: var(--gray-900);
    margin-bottom: 8px;
    letter-spacing: -0.5px;
  }}
  .cover .subtitle {{
    font-size: 20px;
    color: var(--green);
    font-weight: 600;
    margin-bottom: 32px;
  }}
  .cover .meta {{
    font-size: 14px;
    color: var(--gray-600);
    line-height: 2;
  }}
  .cover .logo-text {{
    font-size: 48px;
    font-weight: 300;
    color: var(--green);
    letter-spacing: 2px;
    margin-bottom: 4px;
  }}

  /* Table of Contents */
  .toc {{
    background: var(--gray-50);
    border: 1px solid var(--gray-200);
    border-radius: 8px;
    padding: 28px 36px;
    margin-bottom: 48px;
    page-break-after: always;
  }}
  .toc h2 {{
    font-size: 18px;
    color: var(--gray-800);
    margin-bottom: 16px;
    border: none;
    padding: 0;
  }}
  .toc ol {{
    list-style: none;
    counter-reset: toc-counter;
    padding: 0;
  }}
  .toc li {{
    counter-increment: toc-counter;
    padding: 10px 0;
    border-bottom: 1px solid var(--gray-200);
    font-size: 16px;
  }}
  .toc li:last-child {{ border-bottom: none; }}
  .toc li::before {{
    content: counter(toc-counter) ".";
    color: var(--green);
    font-weight: 700;
    margin-right: 12px;
  }}
  .toc a {{
    color: var(--gray-900);
    text-decoration: none;
    font-weight: 500;
  }}
  .toc a:hover {{ color: var(--green); }}

  /* Section Dividers */
  .section-divider {{
    height: 4px;
    background: linear-gradient(90deg, var(--green), var(--blue));
    border-radius: 2px;
    margin: 60px 0 40px;
  }}
  .document-section:first-of-type .section-divider {{
    margin-top: 0;
  }}

  /* Headings */
  h1 {{
    font-size: 28px;
    color: var(--gray-900);
    margin: 36px 0 16px;
    padding-bottom: 8px;
    border-bottom: 2px solid var(--green);
    letter-spacing: -0.3px;
  }}
  h2 {{
    font-size: 22px;
    color: var(--gray-800);
    margin: 32px 0 12px;
    padding-bottom: 6px;
    border-bottom: 1px solid var(--gray-300);
  }}
  h3 {{
    font-size: 18px;
    color: var(--blue);
    margin: 24px 0 10px;
  }}
  h4 {{
    font-size: 16px;
    color: var(--gray-800);
    margin: 20px 0 8px;
  }}

  /* Paragraphs and Lists */
  p {{ margin: 12px 0; }}
  ul, ol {{ margin: 12px 0 12px 24px; }}
  li {{ margin: 4px 0; }}
  li > ul, li > ol {{ margin: 4px 0 4px 20px; }}

  /* Blockquotes */
  blockquote {{
    border-left: 4px solid var(--green);
    background: var(--green-light);
    padding: 16px 20px;
    margin: 20px 0;
    border-radius: 0 6px 6px 0;
    font-style: italic;
    color: var(--gray-800);
  }}
  blockquote p {{ margin: 4px 0; }}

  /* Tables */
  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 20px 0;
    font-size: 14px;
  }}
  thead {{
    background: var(--gray-800);
    color: #fff;
  }}
  th {{
    padding: 10px 14px;
    text-align: left;
    font-weight: 600;
    font-size: 13px;
    text-transform: uppercase;
    letter-spacing: 0.3px;
  }}
  td {{
    padding: 10px 14px;
    border-bottom: 1px solid var(--gray-200);
    vertical-align: top;
  }}
  tbody tr:nth-child(even) {{ background: var(--gray-50); }}
  tbody tr:hover {{ background: var(--blue-light); }}

  /* Code Blocks */
  pre {{
    background: var(--gray-900);
    color: #E0E0E0;
    padding: 20px 24px;
    border-radius: 8px;
    overflow-x: auto;
    font-family: "SF Mono", "Fira Code", "Cascadia Code", Menlo, Monaco, Consolas, monospace;
    font-size: 13px;
    line-height: 1.6;
    margin: 20px 0;
  }}
  code {{
    font-family: "SF Mono", "Fira Code", Menlo, Monaco, Consolas, monospace;
    font-size: 13px;
  }}
  p > code, li > code, td > code {{
    background: var(--gray-100);
    border: 1px solid var(--gray-300);
    padding: 2px 6px;
    border-radius: 4px;
    color: var(--red);
  }}

  /* Horizontal Rules */
  hr {{
    border: none;
    border-top: 2px solid var(--gray-200);
    margin: 36px 0;
  }}

  /* Strong and Emphasis */
  strong {{ color: var(--gray-900); }}
  em {{ color: var(--gray-800); }}

  /* Links */
  a {{ color: var(--blue); text-decoration: none; }}
  a:hover {{ text-decoration: underline; }}

  /* Print Styles */
  @media print {{
    body {{
      font-size: 12px;
      padding: 20px;
      max-width: 100%;
    }}
    .cover {{ padding: 40px 20px 30px; }}
    .cover h1 {{ font-size: 28px; }}
    .cover .logo-text {{ font-size: 36px; }}
    pre {{
      white-space: pre-wrap;
      word-wrap: break-word;
      font-size: 11px;
      padding: 12px;
    }}
    table {{ font-size: 11px; }}
    th, td {{ padding: 6px 8px; }}
    h1 {{ font-size: 22px; }}
    h2 {{ font-size: 18px; }}
    h3 {{ font-size: 15px; }}
    .section-divider {{
      margin: 30px 0 20px;
    }}
    .document-section {{
      page-break-before: always;
    }}
    .document-section:first-of-type {{
      page-break-before: avoid;
    }}
    .toc {{ page-break-after: always; }}
    a {{ color: var(--gray-900); }}
    a[href]::after {{ content: none !important; }}
  }}

  /* Confidential Banner */
  .confidential {{
    background: var(--orange-light);
    border: 1px solid var(--orange);
    color: var(--orange);
    text-align: center;
    padding: 8px;
    font-weight: 600;
    font-size: 12px;
    text-transform: uppercase;
    letter-spacing: 1px;
    border-radius: 4px;
    margin-bottom: 32px;
  }}

  /* Footer */
  .footer {{
    text-align: center;
    margin-top: 60px;
    padding-top: 20px;
    border-top: 2px solid var(--gray-200);
    color: var(--gray-600);
    font-size: 12px;
  }}
</style>
</head>
<body>

  <div class="cover">
    <div class="logo-text">Arc Connect</div>
    <h1>Provider Dashboard</h1>
    <div class="subtitle">R&D Pre-Read Package</div>
    <div class="meta">
      <strong>ABM Respiratory Care</strong><br>
      Prepared: March 31, 2026<br>
      Classification: Internal — Confidential<br><br>
      <em>Three documents to review before our kickoff brainstorming session</em>
    </div>
  </div>

  <div class="confidential">CONFIDENTIAL — Internal Use Only — ABM Respiratory Care</div>

  <nav class="toc">
    <h2>Document Package Contents</h2>
    <ol>
      {toc_items}
    </ol>
    <p style="margin-top: 16px; font-size: 13px; color: #757575;">
      <strong>How to use this document:</strong> Read Section 1 (Kickoff Brief) first — it frames the opportunity and lays out Epics for Jira.
      Section 2 (Competitive Landscape) provides market context. Section 3 (Full Project Plan) has the deep technical detail and POC specs for reference.
      <br><br>
      <strong>To save as PDF:</strong> Use your browser's Print function (Ctrl/Cmd + P) and select "Save as PDF."
    </p>
  </nav>

  {body_sections}

  <div class="footer">
    <p>Arc Connect Provider Dashboard — R&D Pre-Read Package</p>
    <p>ABM Respiratory Care &copy; 2026 — CONFIDENTIAL</p>
    <p style="margin-top: 8px;">BiWaze&reg; and ABM Respiratory Care&reg; are registered trademarks of ABMRC, LLC.</p>
  </div>

</body>
</html>
"""

output_path = os.path.join(BASE, "ArcConnect_Dashboard_RnD_Package.html")
with open(output_path, "w") as f:
    f.write(full_html)

print(f"Created: {output_path}")
# Get file size
size = os.path.getsize(output_path)
print(f"Size: {size / 1024:.0f} KB")
