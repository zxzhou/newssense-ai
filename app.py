import streamlit as st
import os
from datetime import datetime, timedelta
import requests
from google import genai
from typing import List, Dict, Optional
import time
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Configure page
st.set_page_config(
    page_title="NewsSense AI",
    page_icon="📰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        margin-bottom: 0.5rem;
    }
    .tagline {
        font-size: 1.1rem;
        color: #666;
        margin-bottom: 2rem;
    }
    .article-card {
        border: 1px solid #e0e0e0;
        border-radius: 8px;
        padding: 1.5rem;
        margin-bottom: 1rem;
        background-color: #ffffff;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .article-title {
        font-size: 1.3rem;
        font-weight: bold;
        color: #1a1a1a;
        margin-bottom: 0.5rem;
    }
    .article-source {
        color: #666;
        font-size: 0.9rem;
        margin-bottom: 0.5rem;
    }
    .summary-badge {
        background-color: #e3f2fd;
        color: #1976d2;
        padding: 0.3rem 0.8rem;
        border-radius: 20px;
        font-size: 0.85rem;
        display: inline-block;
        margin: 0.5rem 0;
    }
    .sentiment-positive {
        color: #2e7d32;
        font-weight: bold;
    }
    .sentiment-negative {
        color: #c62828;
        font-weight: bold;
    }
    .sentiment-neutral {
        color: #666;
        font-weight: bold;
    }
    .metric-box {
        background-color: #f5f5f5;
        padding: 1rem;
        border-radius: 8px;
        text-align: center;
    }
    .metric-value {
        font-size: 2rem;
        font-weight: bold;
        color: #1f77b4;
    }
    .metric-label {
        font-size: 0.9rem;
        color: #666;
        margin-top: 0.5rem;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'articles' not in st.session_state:
    st.session_state.articles = []
if 'processed_count' not in st.session_state:
    st.session_state.processed_count = 0
if 'gemini_client' not in st.session_state:
    st.session_state.gemini_client = None
if 'chat_messages' not in st.session_state:
    st.session_state.chat_messages = []

def initialize_gemini(api_key: Optional[str] = None):
    """Initialize Gemini API client using the new v1beta API"""
    if not api_key:
        api_key = os.getenv('GEMINI_API_KEY')
    if not api_key:
        try:
            api_key = st.secrets.get('GEMINI_API_KEY', '')
        except:
            pass
    
    if api_key:
        # Use the new client API format
        return genai.Client(api_key=api_key)
    return None

def fetch_news(keywords: List[str], api_key: str, max_results: int = 20) -> List[Dict]:
    """Fetch news articles from NewsAPI"""
    all_articles = []
    
    for keyword in keywords:
        if not keyword.strip():
            continue
            
        url = "https://newsapi.org/v2/everything"
        params = {
            'q': keyword,
            'apiKey': api_key,
            'sortBy': 'publishedAt',
            'language': 'en',
            'pageSize': min(max_results, 20)  # NewsAPI free tier limit
        }
        
        try:
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            if data.get('status') == 'ok':
                articles = data.get('articles', [])
                for article in articles:
                    article['search_keyword'] = keyword
                all_articles.extend(articles)
        except Exception as e:
            st.error(f"Error fetching news for '{keyword}': {str(e)}")
    
    # Remove duplicates based on title
    seen_titles = set()
    unique_articles = []
    for article in all_articles:
        title = article.get('title', '').lower()
        if title and title not in seen_titles:
            seen_titles.add(title)
            unique_articles.append(article)
    
    # Return all unique articles (max_results per keyword)
    return unique_articles

def summarize_and_analyze(article: Dict, gemini_client, api_key: str = None) -> Dict:
    """Use Gemini to summarize article and analyze sentiment using v1beta API"""
    title = article.get('title', '')
    description = article.get('description', '')
    content = article.get('content', '')
    
    # Get API key if not provided
    if not api_key:
        api_key = os.getenv('GEMINI_API_KEY', '')
    
    # Combine text for analysis
    text_to_analyze = f"{title}\n\n{description}"
    if content:
        # Include more content for better summary
        text_to_analyze += f"\n\n{content[:1000]}"
    
    prompt = f"""Analyze the following news article and provide:
1. A comprehensive one-paragraph summary (4-6 sentences) that captures the key points, context, and implications
2. Sentiment analysis: "positive", "negative", or "neutral"

Article:
{text_to_analyze}

Format your response as:
SUMMARY: [your detailed one-paragraph summary here]
SENTIMENT: [positive/negative/neutral]"""
    
    # Try multiple models if the first one fails
    model_names = [
        'gemma-3-27b-it',  # Try the user's suggested model first
        'gemma-2-27b-it',
        'gemma-2-27b',
        'gemma-2-9b-it',
        'gemini-1.5-flash',
        'gemini-1.5-pro'
    ]
    
    last_error = None
    for model_name in model_names:
        try:
            # Use the client with new API format
            if gemini_client:
                client = gemini_client
            else:
                if api_key:
                    client = genai.Client(api_key=api_key)
                else:
                    continue  # Skip if no API key
            
            response = client.models.generate_content(
                model=model_name,
                contents=prompt,
            )
            result_text = response.text
            break
        except Exception as e:
            last_error = e
            continue
    else:
        # All models failed
        if last_error:
            raise Exception(f"All model attempts failed. Last error: {str(last_error)}")
        else:
            raise Exception("All model attempts failed")
    
    # Parse response
    summary = ""
    sentiment = "neutral"
    
    # Extract summary (may span multiple lines)
    summary_lines = []
    in_summary = False
    
    for line in result_text.split('\n'):
        if line.startswith('SUMMARY:'):
            summary_text = line.replace('SUMMARY:', '').strip()
            if summary_text:
                summary_lines.append(summary_text)
            in_summary = True
        elif line.startswith('SENTIMENT:'):
            in_summary = False
            sentiment_text = line.replace('SENTIMENT:', '').strip().lower()
            if 'positive' in sentiment_text:
                sentiment = "positive"
            elif 'negative' in sentiment_text:
                sentiment = "negative"
            else:
                sentiment = "neutral"
        elif in_summary and line.strip():
            summary_lines.append(line.strip())
    
    summary = ' '.join(summary_lines) if summary_lines else description
    
    # Fallback if no summary extracted
    if not summary or len(summary) < 50:
        summary = description if description else "No summary available"
    
    return {
        'summary': summary,
        'sentiment': sentiment
    }

def chat_about_articles(user_question: str, articles: List[Dict], gemini_client) -> str:
    """Use Gemini to answer questions about retrieved articles using v1beta API"""
    if not articles:
        return "No articles available. Please fetch some news articles first."
    
    # Prepare article context
    articles_context = []
    for i, article in enumerate(articles[:10], 1):  # Limit to 10 articles for context
        title = article.get('title', 'No title')
        summary = article.get('ai_summary', article.get('description', 'No summary'))
        source = article.get('source', {}).get('name', 'Unknown')
        url = article.get('url', '')
        sentiment = article.get('sentiment', 'neutral')
        
        articles_context.append(f"""
Article {i}:
Title: {title}
Source: {source}
Summary: {summary}
Sentiment: {sentiment}
URL: {url}
""")
    
    context_text = '\n'.join(articles_context)
    
    prompt = f"""You are a helpful assistant that answers questions about news articles. 
The user has retrieved {len(articles)} news articles. Here are the details of the articles:

{context_text}

User Question: {user_question}

Please provide a helpful answer based on the articles above. If the question is about a specific article, reference it by title or number. 
If the question cannot be answered from the provided articles, politely say so and suggest what information might be needed.

Answer:"""
    
    # Try multiple models
    model_names = [
        'gemma-3-27b-it',
        'gemma-2-27b-it',
        'gemini-1.5-flash',
        'gemini-1.5-pro'
    ]
    
    for model_name in model_names:
        try:
            response = gemini_client.models.generate_content(
                model=model_name,
                contents=prompt,
            )
            return response.text
        except Exception as e:
            continue
    
    return f"Error generating response: Unable to connect to any available models."

def main():
    # Load API keys from environment variables
    newsapi_key = os.getenv('NEWSAPI_KEY', '')
    gemini_key = os.getenv('GEMINI_API_KEY', '')
    
    # Initialize Gemini client if key is available
    if gemini_key and not st.session_state.gemini_client:
        st.session_state.gemini_client = initialize_gemini(gemini_key)
    
    # Header
    st.markdown('<div class="main-header">📰 NewsSense AI</div>', unsafe_allow_html=True)
    st.markdown('<div class="tagline">A personalized news discovery engine that turns information overload into actionable insights</div>', unsafe_allow_html=True)
    
    # Check for API keys
    if not newsapi_key:
        st.error("❌ NewsAPI key not found!")
        st.markdown("""
        **Please create a `.env` file in the project directory with your API keys:**
        
        1. Create a file named `.env` in the `project-9` directory
        2. Add the following content:
        ```
        NEWSAPI_KEY=your_newsapi_key_here
        GEMINI_API_KEY=your_gemini_api_key_here
        ```
        3. Replace the placeholder values with your actual API keys
        4. Restart the app (click the hamburger menu → Rerun)
        
        See `README.md` or `QUICKSTART.md` for detailed instructions.
        """)
        return
    
    if not gemini_key:
        st.warning("⚠️ Gemini API key not found. AI summarization will be disabled.")
        st.info("To enable AI features, add `GEMINI_API_KEY=your_key` to your `.env` file.")
    
    # Sidebar
    with st.sidebar:
        st.header("⚙️ Settings")
        
        # Keywords input
        st.subheader("🔍 Search Keywords")
        keyword_input = st.text_area(
            "Enter keywords (one per line)",
            value="Product Management\nFinTech\nAI",
            height=150,
            help="Enter keywords you want to track. One keyword per line."
        )
        
        keywords = [k.strip() for k in keyword_input.split('\n') if k.strip()]
        
        st.divider()
        
        # Search options
        st.subheader("📊 Options")
        max_articles = st.slider("Max Articles per Keyword", 1, 50, 20)
        
        # Fetch button
        fetch_button = st.button("🔎 Fetch News", type="primary", use_container_width=True)
        
        # Clear button
        if st.button("🗑️ Clear Results", use_container_width=True):
            st.session_state.articles = []
            st.session_state.processed_count = 0
            st.session_state.chat_messages = []
            st.rerun()
    
    # Main content area
    
    # Create tabs for Articles and Chat
    tab1, tab2 = st.tabs(["📰 Articles", "💬 Chat"])
    
    # Metrics section (only in Articles tab)
    with tab1:
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown(f"""
                <div class="metric-box">
                    <div class="metric-value">{len(st.session_state.articles)}</div>
                    <div class="metric-label">Articles Loaded</div>
                </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
                <div class="metric-box">
                    <div class="metric-value">{st.session_state.processed_count}</div>
                    <div class="metric-label">Articles Processed</div>
                </div>
            """, unsafe_allow_html=True)
        
        st.divider()
    
    # Fetch news
    if fetch_button:
        if not keywords:
            st.error("Please enter at least one keyword.")
            return
        
        with st.spinner(f"Fetching news for {len(keywords)} keyword(s)..."):
            articles = fetch_news(keywords, newsapi_key, max_articles)
            st.session_state.articles = articles
            st.session_state.processed_count = 0
        
        if not articles:
            st.warning("No articles found. Try different keywords or check your API key.")
            return
        
        # Process articles with Gemini
        if gemini_key and st.session_state.gemini_client:
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            for i, article in enumerate(articles):
                status_text.text(f"Processing article {i+1}/{len(articles)}...")
                progress_bar.progress((i + 1) / len(articles))
                
                try:
                    analysis = summarize_and_analyze(article, st.session_state.gemini_client, gemini_key)
                    article['ai_summary'] = analysis['summary']
                    article['sentiment'] = analysis['sentiment']
                except Exception as e:
                    st.warning(f"Error analyzing article '{article.get('title', 'Unknown')[:50]}...': {str(e)}")
                    article['ai_summary'] = article.get('description', 'No summary available')
                    article['sentiment'] = 'neutral'
                
                st.session_state.processed_count += 1
                
                time.sleep(0.5)  # Rate limiting
            
            progress_bar.empty()
            status_text.empty()
            st.success(f"Processed {len(articles)} articles!")
        else:
            # Without Gemini, use basic info
            for article in articles:
                article['ai_summary'] = article.get('description', 'No description available')
                article['sentiment'] = 'neutral'
            st.session_state.processed_count = len(articles)
        
        st.rerun()
    
    # Display articles in Articles tab
    with tab1:
        if st.session_state.articles:
            st.subheader("📰 Latest News")
            
            for article in st.session_state.articles:
                title = article.get('title', 'No title')
                source = article.get('source', {}).get('name', 'Unknown source')
                url = article.get('url', '#')
                published_at = article.get('publishedAt', '')
                summary = article.get('ai_summary', article.get('description', 'No summary available'))
                sentiment = article.get('sentiment', 'neutral')
                keyword = article.get('search_keyword', '')
                
                # Format date
                try:
                    if published_at:
                        pub_date = datetime.fromisoformat(published_at.replace('Z', '+00:00'))
                        date_str = pub_date.strftime('%B %d, %Y at %I:%M %p')
                    else:
                        date_str = "Date unknown"
                except:
                    date_str = published_at if published_at else "Date unknown"
                
                # Sentiment color
                sentiment_class = f"sentiment-{sentiment}"
                sentiment_emoji = "🟢" if sentiment == "positive" else "🔴" if sentiment == "negative" else "⚪"
                
                # Display article card
                st.markdown(f"""
                    <div class="article-card">
                        <div class="article-title">
                            <a href="{url}" target="_blank" style="text-decoration: none; color: inherit;">
                                {title}
                            </a>
                        </div>
                        <div class="article-source">
                            📍 {source} | 🏷️ {keyword} | 📅 {date_str}
                        </div>
                        <div class="summary-badge">💡 AI Summary</div>
                        <p style="margin-top: 0.5rem; line-height: 1.6;">{summary}</p>
                        <div style="margin-top: 1rem;">
                            <span class="{sentiment_class}">
                                {sentiment_emoji} Sentiment: {sentiment.upper()}
                            </span>
                        </div>
                    </div>
                """, unsafe_allow_html=True)
        else:
            st.info("👆 Click 'Fetch News' in the sidebar to start discovering news articles.")
    
    # Chat tab
    with tab2:
        st.subheader("💬 Chat About Articles")
        
        if not st.session_state.articles:
            st.info("👆 Please fetch some news articles first, then come back here to chat about them!")
        elif not gemini_key or not st.session_state.gemini_client:
            st.warning("⚠️ Gemini API key is required for the chat feature. Please add it to your `.env` file.")
        else:
            # Display chat messages
            for message in st.session_state.chat_messages:
                with st.chat_message(message["role"]):
                    st.markdown(message["content"])
            
            # Chat input
            if prompt := st.chat_input("Ask me anything about the articles..."):
                # Add user message
                st.session_state.chat_messages.append({"role": "user", "content": prompt})
                with st.chat_message("user"):
                    st.markdown(prompt)
                
                # Generate response
                with st.chat_message("assistant"):
                    with st.spinner("Thinking..."):
                        response = chat_about_articles(prompt, st.session_state.articles, st.session_state.gemini_client)
                        st.markdown(response)
                        st.session_state.chat_messages.append({"role": "assistant", "content": response})
            
            # Clear chat button
            if st.session_state.chat_messages:
                if st.button("🗑️ Clear Chat", key="clear_chat"):
                    st.session_state.chat_messages = []
                    st.rerun()

if __name__ == "__main__":
    main()

