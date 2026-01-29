# How to Convert STUDENT_GUIDE.md to PDF

There are several ways to convert the markdown guide to PDF. Choose the method that works best for you:

## Method 1: Using Browser (Easiest - No Installation Required) ✅

1. **Open the HTML version:**
   - Run: `python3 convert_to_html.py` (or use the script below)
   - This creates `STUDENT_GUIDE.html`

2. **Open in browser:**
   - Double-click `STUDENT_GUIDE.html` to open in your browser

3. **Print to PDF:**
   - Press `Cmd+P` (Mac) or `Ctrl+P` (Windows/Linux)
   - Select "Save as PDF" as the destination
   - Click "Save"
   - Done! ✅

## Method 2: Using Pandoc (Best Quality)

**Prerequisites:**
- Install Pandoc: https://pandoc.org/installing.html
- Install LaTeX (for PDF generation):
  - Mac: `brew install --cask mactex` or `brew install basictex`
  - Windows: Download MiKTeX from https://miktex.org/download
  - Linux: `sudo apt install texlive-xetex`

**Convert:**
```bash
./convert_to_pdf.sh
```

Or manually:
```bash
pandoc STUDENT_GUIDE.md -o STUDENT_GUIDE.pdf \
  --pdf-engine=xelatex \
  --toc \
  --toc-depth=2 \
  --variable geometry:margin=1in \
  --variable fontsize=11pt
```

## Method 3: Using Python Script

```bash
python3 convert_to_pdf.py
```

This script tries multiple methods automatically.

## Method 4: Online Converters

1. Go to https://www.markdowntopdf.com/
2. Upload `STUDENT_GUIDE.md`
3. Download the PDF

Or use:
- https://dillinger.io/ (has export to PDF)
- https://stackedit.io/ (has export to PDF)

## Method 5: VS Code Extension

If you use VS Code:
1. Install "Markdown PDF" extension
2. Open `STUDENT_GUIDE.md`
3. Right-click → "Markdown PDF: Export (pdf)"

---

## Quick HTML Converter

If you want a quick HTML version for browser printing:

```python
import markdown

with open('STUDENT_GUIDE.md', 'r', encoding='utf-8') as f:
    md_content = f.read()

html = markdown.markdown(md_content, extensions=['toc', 'fenced_code', 'tables'])

html_output = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>NewsSense AI - Student Guide</title>
    <style>
        body {{ font-family: Arial, sans-serif; max-width: 800px; margin: 0 auto; padding: 20px; }}
        h1, h2, h3 {{ color: #1f77b4; }}
        code {{ background: #f4f4f4; padding: 2px 4px; }}
        pre {{ background: #f4f4f4; padding: 10px; overflow-x: auto; }}
        img {{ max-width: 100%; height: auto; }}
        @media print {{ body {{ max-width: 100%; }} }}
    </style>
</head>
<body>
{html}
</body>
</html>"""

with open('STUDENT_GUIDE.html', 'w', encoding='utf-8') as f:
    f.write(html_output)

print("✅ Created STUDENT_GUIDE.html - Open in browser and print to PDF!")
```

Save as `convert_to_html.py` and run: `python3 convert_to_html.py`

---

**Recommended:** Use Method 1 (Browser) for the easiest experience, or Method 2 (Pandoc) for the best quality PDF.

