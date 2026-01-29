#!/bin/bash

# Convert STUDENT_GUIDE.md to PDF using pandoc
# This is the recommended method

INPUT_FILE="STUDENT_GUIDE.md"
OUTPUT_FILE="STUDENT_GUIDE.pdf"

echo "📄 Converting $INPUT_FILE to PDF..."

# Check if pandoc is installed
if ! command -v pandoc &> /dev/null; then
    echo "❌ Pandoc is not installed."
    echo ""
    echo "📦 Install Pandoc:"
    echo "  Mac: brew install pandoc"
    echo "  Windows: Download from https://pandoc.org/installing.html"
    echo "  Linux: sudo apt install pandoc"
    exit 1
fi

# Check if LaTeX is installed (needed for PDF generation)
if ! command -v xelatex &> /dev/null && ! command -v pdflatex &> /dev/null; then
    echo "⚠️  LaTeX is not installed. PDF generation may fail."
    echo ""
    echo "📦 Install LaTeX:"
    echo "  Mac: brew install --cask mactex"
    echo "  Windows: Download MiKTeX from https://miktex.org/download"
    echo "  Linux: sudo apt install texlive-xetex"
    echo ""
    echo "Continuing anyway..."
fi

# Convert to PDF
pandoc "$INPUT_FILE" \
    -o "$OUTPUT_FILE" \
    --pdf-engine=xelatex \
    --variable geometry:margin=1in \
    --variable fontsize=11pt \
    --variable colorlinks=true \
    --toc \
    --toc-depth=2 \
    --highlight-style=tango \
    --standalone

if [ $? -eq 0 ]; then
    echo "✅ Successfully created $OUTPUT_FILE!"
    echo "📁 Location: $(pwd)/$OUTPUT_FILE"
else
    echo "❌ Conversion failed. Try installing LaTeX or use the Python script."
    exit 1
fi

