# NewsSense AI 📰

**A personalized news discovery engine that turns information overload into actionable insights.**

> **👨‍🎓 New to programming?** Check out [STUDENT_GUIDE.md](STUDENT_GUIDE.md) for a beginner-friendly step-by-step tutorial!
> 
> **📄 Need a PDF version?** See [CONVERT_TO_PDF.md](CONVERT_TO_PDF.md) for instructions on converting the guide to PDF.

## Overview

NewsSense AI is a Streamlit-based web application that helps professionals cut through information overload by:
- Fetching news articles based on your specific keywords
- Using Google Gemini AI to summarize articles intelligently
- Analyzing sentiment (positive/negative/neutral) for each article
- Presenting everything in a clean, organized dashboard

**Target KPI**: Reduction in "Time-to-Insight" for users (from 30+ minutes to minutes)

## Features

- 🔍 **Keyword-based News Fetching**: Track multiple keywords simultaneously
- 🤖 **AI-Powered Summaries**: Get concise, actionable summaries using Google Gemini
- 📊 **Sentiment Analysis**: Quickly identify positive, negative, or neutral news
- ⭐ **Relevance Scoring**: Articles ranked by relevance (1-10) to help you prioritize
- 📈 **Metrics Dashboard**: Track processed vs. relevant articles
- 🎨 **Clean UI**: Modern, card-based interface with color-coded sentiment indicators

## Prerequisites

- Python 3.8 or higher
- NewsAPI.org API key (free tier available)
- Google Gemini API key (free tier available)

## Setup Instructions

### 1. Clone or Navigate to Project Directory

```bash
cd newssense-ai
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure API Keys (REQUIRED)

**You must create a `.env` file with your API keys before running the app.**

#### Step 1: Create the `.env` file

Create a file named `.env` in the `newssense-ai` directory:

```bash
# On macOS/Linux
touch .env

# Or copy from template
cp env_template.txt .env
```

#### Step 2: Add your API keys

Open the `.env` file and add your API keys:

```
NEWSAPI_KEY=your_newsapi_key_here
GEMINI_API_KEY=your_gemini_api_key_here
```

Replace `your_newsapi_key_here` and `your_gemini_api_key_here` with your actual API keys.

**Important:** 
- Do not use quotes around the values
- Do not add spaces around the `=` sign
- The `.env` file should be in the same directory as `app.py`

The app will automatically load these keys when you start it.

### 4. Get Your API Keys

**You need to get both API keys before creating the `.env` file:**

**NewsAPI.org:**
1. Visit https://newsapi.org/register
2. Sign up for a free account
3. Copy your API key from the dashboard

**Google Gemini:**
1. Visit https://makersuite.google.com/app/apikey
2. Sign in with your Google account
3. Create a new API key
4. Copy the key

### 5. Run the Application

```bash
streamlit run app.py
```

The app will open in your default browser at `http://localhost:8501`

## Usage

1. **Set Keywords**: Enter keywords you want to track (one per line) in the sidebar, e.g.:
   - Product Management
   - FinTech
   - AI
3. **Configure Options**: Adjust the maximum number of articles to fetch
4. **Fetch News**: Click the "Fetch News" button
5. **Review Results**: Browse articles sorted by relevance, read AI summaries, and check sentiment indicators

## Technical Architecture

### Data Flow

```
User Input (Keywords) 
  ↓
NewsAPI.org (REST API)
  ↓
Article Data (JSON)
  ↓
Google Gemini API (Summarization & Sentiment)
  ↓
Processed Articles with AI Insights
  ↓
Streamlit Dashboard (Visualization)
```

### Components

- **Data Sourcing**: NewsAPI.org JSON REST API
- **Intelligence Layer**: Google Gemini API (gemma-2-27b-it model with automatic fallbacks)
- **Frontend**: Streamlit (Python-based web framework)

## Project Structure

```
newssense-ai/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── .env.example        # Example environment variables
├── .env                # Your actual API keys (create this)
└── README.md           # This file
```

## Features Breakdown

### Sidebar
- Keyword input (one per line)
- Search options (max articles slider)
- Fetch and Clear buttons

### Main Dashboard
- **Metrics Section**: 
  - Articles Loaded
  - Articles Processed
  - Relevant Articles
  - Relevance Rate
- **Article Cards**: 
  - Title (clickable link)
  - Source, keyword, date, relevance score
  - AI-generated summary badge
  - Sentiment indicator (🟢 positive, 🔴 negative, ⚪ neutral)

## Limitations & Notes

- **NewsAPI Free Tier**: Limited to 100 requests per day
- **Gemini API**: Rate limits apply based on your tier
- **Processing Time**: AI analysis takes a few seconds per article
- **Article Limit**: Free NewsAPI tier returns up to 20 articles per query

## Troubleshooting

### "No articles found"
- Check your NewsAPI key is correct
- Verify keywords are valid
- Check if you've exceeded daily API limits

### "Error analyzing article"
- Verify your Gemini API key is correct
- Check your internet connection
- Ensure you haven't exceeded API rate limits

### API Key Not Working
- **Make sure you created a `.env` file** in the project directory (not in a subdirectory)
- Verify the `.env` file format is correct (no quotes, no spaces around `=`)
- Check that keys are entered correctly (no extra spaces or newlines)
- Restart the app after creating or modifying the `.env` file
- Check API key validity on respective provider dashboards
- Verify the `.env` file is in the same directory as `app.py`

## Future Enhancements

Potential improvements:
- Caching articles to reduce API calls
- Export articles to PDF/CSV
- Email digest functionality
- Custom sentiment thresholds
- Article bookmarking
- Historical trend analysis
- Multi-language support

## License

This project is for educational and personal use.

## Support

For issues or questions:
1. Check the troubleshooting section
2. Verify API keys are valid
3. Check API provider status pages

---

**Built with ❤️ using Streamlit, NewsAPI, and Google Gemini**

