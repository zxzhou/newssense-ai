#!/bin/bash

# NewsSense AI - Environment Setup Script
# This script helps you set up your .env file with API keys

echo "📰 NewsSense AI - Environment Setup"
echo "===================================="
echo ""

# Check if .env already exists
if [ -f .env ]; then
    echo "⚠️  .env file already exists."
    read -p "Do you want to overwrite it? (y/N): " overwrite
    if [ "$overwrite" != "y" ] && [ "$overwrite" != "Y" ]; then
        echo "Setup cancelled."
        exit 0
    fi
fi

echo "Enter your API keys (press Enter to skip):"
echo ""

# Get NewsAPI key
read -p "NewsAPI Key: " newsapi_key
if [ -z "$newsapi_key" ]; then
    newsapi_key="your_newsapi_key_here"
fi

# Get Gemini key
read -p "Gemini API Key: " gemini_key
if [ -z "$gemini_key" ]; then
    gemini_key="your_gemini_api_key_here"
fi

# Create .env file
cat > .env << EOF
# NewsSense AI - Environment Variables
# Generated on $(date)

# NewsAPI.org API Key
# Get your free API key from: https://newsapi.org/register
NEWSAPI_KEY=$newsapi_key

# Google Gemini API Key
# Get your API key from: https://makersuite.google.com/app/apikey
GEMINI_API_KEY=$gemini_key
EOF

echo ""
echo "✅ .env file created successfully!"
echo ""
echo "Next steps:"
echo "1. Install dependencies: pip install -r requirements.txt"
echo "2. Run the app: streamlit run app.py"
echo ""

