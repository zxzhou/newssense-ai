# NewsSense AI - Step-by-Step Student Guide 📚

**A beginner-friendly guide to building your personalized news discovery engine**

This guide is designed for students with limited programming experience. Follow these steps carefully, and you'll have a working news app by the end!

---

## 🎯 What You'll Build

**NewsSense AI** is a Streamlit-based web application that helps professionals cut through information overload by:

- 🔍 **Fetching news articles** based on your specific keywords
- 🤖 **Using Google Gemini AI** to summarize articles intelligently
- 📊 **Analyzing sentiment** (positive/negative/neutral) for each article
- 📰 **Presenting everything** in a clean, organized dashboard

> 💡 **Goal:** Transform 30+ minutes of daily news browsing into minutes of actionable insights!

---

## 📋 Table of Contents

1. [Prerequisites](#prerequisites)
2. [Step 1: Get Your API Keys](#step-1-get-your-api-keys)
3. [Step 2: Set Up Your Development Environment](#step-2-set-up-your-development-environment)
4. [Step 3: Create the Project Structure](#step-3-create-the-project-structure)
5. [Step 4: Install Dependencies](#step-4-install-dependencies)
6. [Step 5: Configure API Keys](#step-5-configure-api-keys)
7. [Step 6: Build the Application](#step-6-build-the-application)
8. [Step 7: Test Your Application](#step-7-test-your-application)
9. [Step 8: Save Your Code to GitHub](#step-8-save-your-code-to-github)
10. [Step 9: Design and Expand (Your Turn!)](#step-9-design-and-expand-your-turn)
11. [Troubleshooting](#troubleshooting)

---

## Prerequisites

Before you start, make sure you have:
- A computer (Mac, Windows, or Linux)
- Internet connection
- Basic understanding of how to use a computer
- **No prior programming experience required!** 🎉

---

**Sample UI Preview:**

![NewsSense AI Interface](NewsSense_AI.png)

*This is what your app should look like when running!*


## Step 1: Get Your API Keys

API keys are like passwords that allow your app to access external services. You'll need two keys:

### 1.1 Get NewsAPI Key (Free)

**NewsAPI** provides news articles from various sources.

1. **Go to NewsAPI website:**
   - Open your web browser
   - Visit: https://newsapi.org/register

2. **Create an account:**
   - Click "Get API Key" or "Sign Up"
   - Fill in your email address
   - Choose a password
   - Click "Create Account"

3. **Get your API key:**
   - After signing up, you'll see your API key on the dashboard
   - It looks like: `a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6`
   - **IMPORTANT:** Copy this key and save it somewhere safe (like a text file)
   - Free tier: 100 requests per day (perfect for learning!)

### 1.2 Get LLM API Key (Choose One)

You need an AI model to summarize articles. Choose one:

#### Option A: Google Gemini (Recommended - Free Tier Available)

1. **Go to Google AI Studio:**
   - Visit: https://makersuite.google.com/app/apikey
   - Sign in with your Google account

2. **Create API key:**
   - Click "Create API Key"
   - Select "Create API key in new project" (or use existing project)
   - Copy your API key
   - It looks like: `AIzaSyAbCdEfGhIjKlMnOpQrStUvWxYz`
   - **Save this key!**

#### Option B: OpenAI (Alternative)

1. **Go to OpenAI:**
   - Visit: https://platform.openai.com/api-keys
   - Sign up or log in

2. **Create API key:**
   - Click "Create new secret key"
   - Copy the key (you'll only see it once!)
   - **Save this key immediately!**
   - Note: OpenAI requires a paid account (but has free credits for new users)

**✅ Checkpoint:** You should now have:
- [ ] NewsAPI key saved
- [ ] Gemini or OpenAI API key saved

---

## Step 2: Set Up Your Development Environment

You'll use an AI-powered code editor to help you build the app. These tools can write code for you!

### 2.1 Choose Your AI Code Editor

**Recommended: Cursor** (Best for beginners)

1. **Download Cursor:**
   - Visit: https://cursor.sh/
   - Click "Download"
   - Install the application (follow the installation wizard)

2. **Open Cursor:**
   - Launch Cursor from your applications folder
   - It looks similar to VS Code but with AI superpowers!

**Alternative Options:**
- **Claude Code** (if you are comfortable with terminal CLI)
- **CodeX** (From OpenAI)

### 2.2 Install Python

Your app uses Python programming language.

1. **Check if Python is installed:**
   - Open Terminal (Mac/Linux) or Command Prompt (Windows)
   - Type: `python --version`
   - If you see a version number (like "Python 3.11.0"), you're good!
   - If you see an error, continue to step 2

2. **Install Python (if needed):**
   - **Mac:** Python usually comes pre-installed. If not, visit: https://www.python.org/downloads/
   - **Windows:** Download from: https://www.python.org/downloads/
     - **IMPORTANT:** Check "Add Python to PATH" during installation!
   - **Linux:** Usually pre-installed. If not: `sudo apt install python3`

3. **Verify installation:**
   - Close and reopen Terminal/Command Prompt
   - Type: `python --version` again
   - You should see a version number

**✅ Checkpoint:** You should now have:
- [ ] Cursor (or another AI code editor) installed
- [ ] Python installed and verified

---

## Step 3: Create the Project Structure

Now let's set up your project folder.

### 3.1 Create Project Folder

1. **Choose a location:**
   - Create a folder on your Desktop called `my-news-app`
   - Or use any location you prefer

2. **Open in Cursor:**
   - Open Cursor
   - Click "File" → "Open Folder"
   - Select your `my-news-app` folder

### 3.2 Create Project Files

In Cursor, create these files (right-click → New File):

1. **`app.py`** - Main application file (we'll build this)
2. **`requirements.txt`** - List of Python packages needed
3. **`.env`** - Your API keys (we'll add this later)
4. **`README.md`** - Project documentation

**✅ Checkpoint:** You should now have:
- [ ] Project folder created
- [ ] Folder opened in Cursor
- [ ] Empty files created (app.py, requirements.txt, .env, README.md)

---

## Step 4: Install Dependencies

Dependencies are pre-written code libraries that make building easier.

### 4.1 Create requirements.txt

Open `requirements.txt` in Cursor and add:

```
streamlit>=1.28.0
requests>=2.31.0
google-generativeai>=0.3.0
google-genai>=0.2.0
python-dotenv>=1.0.0
```

**What these do:**
- `streamlit` - Creates the web interface
- `requests` - Fetches news from the internet
- `google-generativeai` & `google-genai` - AI model access
- `python-dotenv` - Securely loads API keys

### 4.2 Install the Packages

1. **Open Terminal in Cursor:**
   - Click "Terminal" → "New Terminal" (or press `` Ctrl+` ``)

2. **Install packages:**
   - Type: `pip install -r requirements.txt`
   - Press Enter
   - Wait for installation to complete (may take 1-2 minutes)

**✅ Checkpoint:** You should now have:
- [ ] requirements.txt created with packages listed
- [ ] All packages installed successfully

---

## Step 5: Configure API Keys

Now let's add your API keys securely.

### 5.1 Create .env File

1. **Open `.env` file in Cursor**

2. **Add your API keys:**
   ```
   NEWSAPI_KEY=your_newsapi_key_here
   GEMINI_API_KEY=your_gemini_key_here
   ```

3. **Replace the placeholders:**
   - Replace `your_newsapi_key_here` with your actual NewsAPI key
   - Replace `your_gemini_key_here` with your actual Gemini key
   - **No spaces around the `=` sign!**
   - **No quotes needed!**

   Example:
   ```
   NEWSAPI_KEY=a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6
   GEMINI_API_KEY=AIzaSyAbCdEfGhIjKlMnOpQrStUvWxYz
   ```

4. **Save the file** (Ctrl+S or Cmd+S)

**⚠️ IMPORTANT:** Never share your `.env` file or commit it to public repositories!

**✅ Checkpoint:** You should now have:
- [ ] .env file created
- [ ] Both API keys added correctly

---

## Step 6: Build the Application

Now the fun part! Let's build your app. You have the option:

### Use AI Assistant (Recommended for Beginners)

1. **Open Cursor's AI Chat:**
   - Press `Ctrl+L` (or `Cmd+L` on Mac)
   - This opens the AI assistant

2. **Ask Cursor to build the app:**
   - Type or your prompt, remeber to be specific: "Create a Streamlit news app that:
     - Fetches news from NewsAPI based on keywords
     - Uses Gemini AI to summarize articles
     - Shows sentiment analysis
     - Has a chat feature to ask questions about articles
     - Uses API keys from .env file"
   
   - Cursor will generate the code for you!

### 6.1 Key Features to Include

Your app should have:

1. **Sidebar with:**
   - Keyword input (text area)
   - Max articles slider
   - Fetch button

2. **Main area with:**
   - Article cards showing:
     - Title (clickable link)
     - Source and date
     - AI-generated summary
     - Sentiment indicator

3. **Chat tab:**
   - Ability to ask questions about articles
   - AI responses based on article content

**✅ Checkpoint:** You should now have:
- [ ] app.py file with complete code
- [ ] Code saved and ready to run

---

## Step 7: Test Your Application

Time to see your app in action!

### 7.1 Run the Application

1. **Open Terminal in Cursor** (if not already open)

2. **Run the app:**
   - Type: `streamlit run app.py`
   - Press Enter

3. **Wait for the app to start:**
   - You'll see: "You can now view your Streamlit app in your browser"
   - The app will automatically open in your browser
   - URL will be: `http://localhost:8501`


### 7.2 Test the Features

1. **Enter keywords:**
   - In the sidebar, type keywords like: "AI", "Technology", "Science"
   - One keyword per line

2. **Fetch news:**
   - Click "Fetch News" button
   - Wait for articles to load and be processed

3. **View articles:**
   - Scroll through the article cards
   - Check the summaries and sentiment
   - Click article titles to open full articles

4. **Test chat:**
   - Go to the "Chat" tab
   - Ask questions like:
     - "What are the main themes in these articles?"
     - "Which articles are positive?"
     - "Summarize the most important news"

### 7.3 Common Issues

**Problem:** "Module not found"
- **Solution:** Run `pip install -r requirements.txt` again

**Problem:** "API key not found"
- **Solution:** Check your `.env` file is in the same folder as `app.py`
- **Solution:** Make sure there are no spaces around `=` in `.env`

**Problem:** "No articles found"
- **Solution:** Check your NewsAPI key is correct
- **Solution:** Try different keywords
- **Solution:** Check if you've exceeded daily limit (100 requests/day)

**Problem:** "Error analyzing article"
- **Solution:** Check your Gemini API key is correct
- **Solution:** Wait a moment and try again (rate limiting)

**✅ Checkpoint:** You should now have:
- [ ] App running successfully
- [ ] Articles displaying correctly
- [ ] Chat feature working

---

## Step 8: Save Your Code to GitHub

Now that your app is working, let's save it to GitHub! GitHub is like a "cloud storage" for your code that lets you:
- Back up your work
- Share your project
- Track changes over time
- Collaborate with others

### 8.1 Create a GitHub Account

1. **Go to GitHub:**
   - Visit: https://github.com/
   - Click "Sign up" in the top right

2. **Create your account:**
   - Enter your email address
   - Choose a username (this will be your GitHub profile name)
   - Create a password
   - Verify your email address

3. **Complete setup:**
   - Follow the on-screen instructions
   - Choose the free plan (it's perfect for learning!)

**✅ Checkpoint:** You should now have:
- [ ] GitHub account created
- [ ] Email verified
- [ ] Logged into GitHub

### 8.2 Install Git

Git is the tool that lets you save code to GitHub. It's like a "save button" for your code.

1. **Check if Git is installed:**
   - Open Terminal in Cursor
   - Type: `git --version`
   - If you see a version number (like "git version 2.40.0"), you're good!
   - If you see an error, continue to step 2

2. **Install Git (if needed):**
   - **Mac:** 
     - Git usually comes pre-installed
     - If not: `brew install git` (if you have Homebrew)
     - Or download from: https://git-scm.com/download/mac
   - **Windows:**
     - Download from: https://git-scm.com/download/win
     - Run the installer (use default settings)
   - **Linux:**
     - Run: `sudo apt install git` (Ubuntu/Debian)
     - Or: `sudo yum install git` (CentOS/RHEL)

3. **Configure Git:**
   - In Terminal, type:
     ```bash
     git config --global user.name "Your Name"
     git config --global user.email "your.email@example.com"
     ```
   - Replace with your actual name and email
   - Press Enter after each command

**✅ Checkpoint:** You should now have:
- [ ] Git installed
- [ ] Git configured with your name and email

### 8.3 Create a .gitignore File

A `.gitignore` file tells Git which files to NOT save (like your API keys!).

1. **Create `.gitignore` file:**
   - In Cursor, right-click in your project folder
   - Select "New File"
   - Name it: `.gitignore`

2. **Add content to `.gitignore`:**
   ```
   # Environment variables (contains API keys - NEVER share!)
   .env
   .streamlit/secrets.toml

   # Python cache files
   __pycache__/
   *.py[cod]
   *$py.class
   *.so
   .Python

   # Virtual environments
   env/
   venv/
   ENV/
   .venv

   # IDE files
   .vscode/
   .idea/
   *.swp
   *.swo

   # OS files
   .DS_Store
   Thumbs.db
   ```

3. **Save the file** (Ctrl+S or Cmd+S)

**⚠️ IMPORTANT:** This ensures your `.env` file (with API keys) is NEVER uploaded to GitHub!

**✅ Checkpoint:** You should now have:
- [ ] `.gitignore` file created
- [ ] `.env` file listed in `.gitignore`

### 8.4 Create a GitHub Repository

1. **Go to GitHub:**
   - Visit: https://github.com/
   - Make sure you're logged in

2. **Create a new repository:**
   - Click the "+" icon in the top right
   - Select "New repository"

3. **Fill in repository details:**
   - **Repository name:** `newsense-ai` (or any name you like)
   - **Description:** "A personalized news discovery engine"
   - **Visibility:** Choose "Public" (so you can share it!) or "Private"
   - **DO NOT** check "Initialize with README" (we already have files)
   - Click "Create repository"

4. **Copy the repository URL:**
   - GitHub will show you a page with instructions
   - Copy the repository URL (looks like: `https://github.com/yourusername/newsense-ai.git`)
   - Save this URL - you'll need it!

**✅ Checkpoint:** You should now have:
- [ ] GitHub repository created
- [ ] Repository URL copied

### 8.5 Initialize Git in Your Project

1. **Open Terminal in Cursor:**
   - Make sure you're in your project folder
   - Type: `pwd` to see current directory
   - If not in your project folder, type: `cd path/to/your/project`

2. **Initialize Git:**
   ```bash
   git init
   ```
   - This creates a Git repository in your folder

3. **Add all files:**
   ```bash
   git add .
   ```
   - This stages all your files (except those in `.gitignore`)

4. **Create your first commit:**
   ```bash
   git commit -m "Initial commit: NewsSense AI app"
   ```
   - This saves your code with a message
   - The `-m` flag adds a message describing what you're saving

**✅ Checkpoint:** You should now have:
- [ ] Git initialized in your project
- [ ] Files added to Git
- [ ] First commit created

### 8.6 Connect to GitHub and Push

1. **Add GitHub as remote:**
   ```bash
   git remote add origin https://github.com/yourusername/newsense-ai.git
   ```
   - Replace `yourusername/newsense-ai` with your actual repository URL
   - This connects your local project to GitHub

2. **Rename main branch (if needed):**
   ```bash
   git branch -M main
   ```
   - This ensures your branch is named "main" (GitHub's default)

3. **Push to GitHub:**
   ```bash
   git push -u origin main
   ```
   - This uploads your code to GitHub
   - You may be asked to log in - use your GitHub username and a Personal Access Token (see below)

4. **Authentication:**
   - If asked for password, you need a **Personal Access Token** (not your GitHub password)
   - **Create a token:**
     1. Go to: https://github.com/settings/tokens
     2. Click "Generate new token" → "Generate new token (classic)"
     3. Give it a name: "NewsSense AI Project"
     4. Select expiration (30 days is fine for learning)
     5. Check "repo" scope
     6. Click "Generate token"
     7. **Copy the token immediately** (you won't see it again!)
   - Use this token as your password when pushing

**✅ Checkpoint:** You should now have:
- [ ] Code pushed to GitHub
- [ ] Repository visible on GitHub.com

### 8.7 Verify Your Code is on GitHub

1. **Visit your repository:**
   - Go to: `https://github.com/yourusername/newsense-ai`
   - You should see all your files!

2. **Check important things:**
   - ✅ `app.py` is there
   - ✅ `requirements.txt` is there
   - ✅ `README.md` is there
   - ✅ `.env` is **NOT** there (good! It's in `.gitignore`)

3. **View your code:**
   - Click on any file to view it
   - You can see your code online!

### 8.8 Making Future Changes

Whenever you make changes to your code:

1. **Check what changed:**
   ```bash
   git status
   ```
   - Shows which files you modified

2. **Add your changes:**
   ```bash
   git add .
   ```
   - Stages all changes

3. **Commit with a message:**
   ```bash
   git commit -m "Added dark mode feature"
   ```
   - Replace the message with what you actually changed

4. **Push to GitHub:**
   ```bash
   git push
   ```
   - Uploads your changes

**Pro Tip:** Commit often! It's like saving your game - you can always go back to a previous version.

### 8.9 Common Git Commands

Here are the commands you'll use most:

```bash
# Check status
git status

# Add all changes
git add .

# Commit changes
git commit -m "Your message here"

# Push to GitHub
git push

# Pull latest changes (if working on multiple computers)
git pull

# View commit history
git log
```

**✅ Checkpoint:** You should now have:
- [ ] Code saved to GitHub
- [ ] Understanding of basic Git commands
- [ ] Ability to push future changes

---

## Step 9: Design and Expand (Your Turn!)

Now that you have a working app, it's time to make it your own! Here are ideas to expand:

### 9.1 Design Improvements

**Visual Design:**
- [ ] Change colors and styling
- [ ] Add custom fonts
- [ ] Create a logo or header image
- [ ] Improve article card layout
- [ ] Add animations or transitions

**User Experience:**
- [ ] Add filters (by date, source, sentiment)
- [ ] Add sorting options
- [ ] Add bookmark/favorite articles feature
- [ ] Add export to PDF/CSV
- [ ] Add dark mode toggle


## Troubleshooting

### Common Errors and Solutions

**Error: "streamlit: command not found"**
- **Solution:** Install Streamlit: `pip install streamlit`

**Error: "ModuleNotFoundError: No module named 'X'"**
- **Solution:** Install missing module: `pip install X`

**Error: "Port 8501 is already in use"**
- **Solution:** Close other Streamlit apps or use: `streamlit run app.py --server.port 8502`

**Error: "API rate limit exceeded"**
- **Solution:** Wait a few minutes or upgrade your API plan

**Error: "Invalid API key"**
- **Solution:** Double-check your API keys in `.env` file
- **Solution:** Make sure keys don't have extra spaces or quotes

**Error: "git: command not found"**
- **Solution:** Install Git (see Step 8.2)
- **Solution:** Restart Terminal after installing

**Error: "Permission denied" when pushing to GitHub**
- **Solution:** Use Personal Access Token instead of password
- **Solution:** Make sure token has "repo" scope enabled

**Error: "remote origin already exists"**
- **Solution:** Remove existing remote: `git remote remove origin`
- **Solution:** Then add it again with correct URL

**Error: ".env file showing on GitHub"**
- **Solution:** Check `.gitignore` includes `.env`
- **Solution:** Remove from Git: `git rm --cached .env` then commit

### Getting Help

1. **Check documentation:**
   - Streamlit: https://docs.streamlit.io/
   - NewsAPI: https://newsapi.org/docs
   - Google Gemini: https://ai.google.dev/docs

2. **Ask Cursor:**
   - Describe your problem
   - Ask for code examples
   - Request explanations

3. **Search online:**
   - Google your error message
   - Check Stack Overflow
   - Look at GitHub issues

4. **Ask for help:**
   - Classmates
   - Instructors
   - Online communities

---

## 🎉 Congratulations!

You've built your own news discovery app! Here's what you've accomplished:

- ✅ Set up a development environment
- ✅ Obtained and configured API keys
- ✅ Built a functional web application
- ✅ Integrated AI for summarization
- ✅ Created an interactive chat feature
- ✅ Learned to expand and customize

### Next Steps

1. **Keep learning:**
   - Practice with more features
   - Try different AI models
   - Experiment with designs

2. **Share your work:**
   - Show friends and family
   - Get feedback
   - Improve based on suggestions

3. **Build more projects:**
   - Apply what you learned
   - Try new ideas
   - Keep coding!

---

## 📚 Additional Resources

- **Streamlit Tutorial:** https://docs.streamlit.io/get-started
- **Python Basics:** https://www.python.org/about/gettingstarted/
- **NewsAPI Docs:** https://newsapi.org/docs
- **Gemini API Docs:** https://ai.google.dev/docs
- **Cursor Documentation:** https://cursor.sh/docs
- **Git/GitHub Tutorial:** https://docs.github.com/en/get-started/quickstart
- **Git Basics:** https://git-scm.com/doc
- **GitHub Guides:** https://guides.github.com/

---

**Happy Coding! 🚀**

*Remember: Every expert was once a beginner. Keep practicing and don't be afraid to experiment!*

