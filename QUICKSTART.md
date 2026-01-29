# Quick Start Guide 🚀

Get NewsSense AI running in 5 minutes!

## Step 1: Install Dependencies

```bash
cd newssense-ai
pip install -r requirements.txt
```

## Step 2: Get Your API Keys

**You need to get both API keys before setting them up:**

### NewsAPI.org (Free)
1. Go to https://newsapi.org/register
2. Sign up (free tier: 100 requests/day)
3. Copy your API key from the dashboard

### Google Gemini (Free)
1. Go to https://makersuite.google.com/app/apikey
2. Sign in with Google account
3. Create a new API key
4. Copy the key

## Step 3: Create `.env` File (REQUIRED)

**You must create a `.env` file with your API keys before running the app.**

### Method 1: Using the Setup Script (Easiest)

```bash
./setup_env.sh
```

Follow the prompts to enter your API keys. This will create the `.env` file automatically.

### Method 2: Manual Setup

1. Create a `.env` file in the `newssense-ai` directory:
   ```bash
   touch .env
   ```

2. Open the `.env` file in a text editor and add:
   ```
   NEWSAPI_KEY=your_newsapi_key_here
   GEMINI_API_KEY=your_gemini_api_key_here
   ```

3. Replace `your_newsapi_key_here` and `your_gemini_api_key_here` with your actual API keys.

**Important:** 
- The `.env` file must be in the same directory as `app.py`
- Do not use quotes around the values
- Do not add spaces around the `=` sign

## Step 4: Run the App

```bash
streamlit run app.py
```

The app will automatically open in your browser at `http://localhost:8501`

## Step 5: Use the App

1. **Add Keywords** in the sidebar (e.g., "Product Management", "FinTech")
2. **Click "Fetch News"**
3. **Browse** articles sorted by relevance with AI summaries!

**Note:** If you see an error about missing API keys, make sure your `.env` file is created correctly and restart the app.

## Troubleshooting

- **"NewsAPI key not found"**: Make sure you created a `.env` file with `NEWSAPI_KEY=your_key` and restart the app
- **"Module not found"**: Run `pip install -r requirements.txt`
- **"No articles found"**: Check your NewsAPI key is correct in `.env` and check daily limit
- **"Error analyzing article"**: Verify your Gemini API key is correct in `.env`
- **Port already in use**: Streamlit will automatically use the next available port
- **Keys not loading**: Make sure `.env` file is in the same directory as `app.py` and restart the app

## Need Help?

Check the full [README.md](README.md) for detailed documentation.

---

**Happy news discovery! 📰✨**

