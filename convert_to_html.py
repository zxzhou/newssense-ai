#!/usr/bin/env python3
"""
Convert STUDENT_GUIDE.md to HTML for easy PDF conversion via browser
"""

import markdown
import os

def convert_to_html():
    """Convert markdown to HTML"""
    input_file = "STUDENT_GUIDE.md"
    output_file = "STUDENT_GUIDE.html"
    
    try:
        # Read markdown file
        with open(input_file, 'r', encoding='utf-8') as f:
            md_content = f.read()
        
        # Convert markdown to HTML
        html_content = markdown.markdown(
            md_content, 
            extensions=['toc', 'fenced_code', 'tables', 'codehilite']
        )
        
        # Add CSS styling
        html_output = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>NewsSense AI - Student Guide</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
            line-height: 1.6;
            color: #333;
            max-width: 900px;
            margin: 0 auto;
            padding: 20px;
            background-color: #fff;
        }}
        
        h1 {{
            color: #1f77b4;
            font-size: 2.5em;
            margin-bottom: 0.5em;
            border-bottom: 3px solid #1f77b4;
            padding-bottom: 0.3em;
        }}
        
        h2 {{
            color: #1f77b4;
            font-size: 1.8em;
            margin-top: 1.5em;
            margin-bottom: 0.8em;
            border-bottom: 2px solid #e0e0e0;
            padding-bottom: 0.3em;
        }}
        
        h3 {{
            color: #1f77b4;
            font-size: 1.4em;
            margin-top: 1.2em;
            margin-bottom: 0.6em;
        }}
        
        h4 {{
            color: #666;
            font-size: 1.2em;
            margin-top: 1em;
            margin-bottom: 0.5em;
        }}
        
        p {{
            margin-bottom: 1em;
        }}
        
        ul, ol {{
            margin-left: 2em;
            margin-bottom: 1em;
        }}
        
        li {{
            margin-bottom: 0.5em;
        }}
        
        code {{
            background-color: #f4f4f4;
            padding: 2px 6px;
            border-radius: 3px;
            font-family: 'Courier New', Courier, monospace;
            font-size: 0.9em;
            color: #c7254e;
        }}
        
        pre {{
            background-color: #f4f4f4;
            padding: 15px;
            border-radius: 5px;
            overflow-x: auto;
            margin: 1em 0;
            border-left: 4px solid #1f77b4;
        }}
        
        pre code {{
            background-color: transparent;
            padding: 0;
            color: #333;
        }}
        
        blockquote {{
            border-left: 4px solid #1f77b4;
            padding-left: 1em;
            margin: 1em 0;
            color: #666;
            font-style: italic;
        }}
        
        img {{
            max-width: 100%;
            height: auto;
            border: 1px solid #ddd;
            border-radius: 5px;
            margin: 1em 0;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}
        
        a {{
            color: #1f77b4;
            text-decoration: none;
        }}
        
        a:hover {{
            text-decoration: underline;
        }}
        
        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 1em 0;
        }}
        
        th, td {{
            border: 1px solid #ddd;
            padding: 8px;
            text-align: left;
        }}
        
        th {{
            background-color: #1f77b4;
            color: white;
        }}
        
        tr:nth-child(even) {{
            background-color: #f9f9f9;
        }}
        
        .toc {{
            background-color: #f9f9f9;
            padding: 1em;
            border-radius: 5px;
            margin: 1em 0;
        }}
        
        @media print {{
            body {{
                max-width: 100%;
                padding: 10px;
            }}
            
            h1, h2, h3 {{
                page-break-after: avoid;
            }}
            
            pre, blockquote {{
                page-break-inside: avoid;
            }}
            
            img {{
                page-break-inside: avoid;
            }}
        }}
    </style>
</head>
<body>
{html_content}
</body>
</html>"""
        
        # Write HTML file
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(html_output)
        
        print(f"✅ Successfully created {output_file}!")
        print(f"📁 Location: {os.path.abspath(output_file)}")
        print("\n📄 To convert to PDF:")
        print("   1. Open STUDENT_GUIDE.html in your browser")
        print("   2. Press Cmd+P (Mac) or Ctrl+P (Windows/Linux)")
        print("   3. Select 'Save as PDF'")
        print("   4. Click 'Save'")
        
        return True
        
    except FileNotFoundError:
        print(f"❌ Error: {input_file} not found!")
        return False
    except ImportError:
        print("❌ Error: markdown library not installed.")
        print("\n📦 Install it with: pip install markdown")
        return False
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False

if __name__ == "__main__":
    convert_to_html()

