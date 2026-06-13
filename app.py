import streamlit as st
import requests
import pandas as pd

# =====================================
# CONFIG
# =====================================

API_KEY = "pub_2a45d7dc04cd4650b11a347ce346fe30"
BASE_URL = "https://newsdata.io/api/1/latest"

st.set_page_config(
    page_title="News Dashboard",
    page_icon="📰",
    layout="wide"
)

# =====================================
# FETCH NEWS FUNCTION
# =====================================

@st.cache_data(ttl=300)
def fetch_news(country, category, keyword):

    params = {
        "apikey": API_KEY,
        "country": country,
        "category": category
    }

    if keyword:
        params["q"] = keyword

    response = requests.get(BASE_URL, params=params)

    if response.status_code == 200:
        return response.json()

    return None


# =====================================
# SIDEBAR
# =====================================

st.sidebar.title("News Filters")

country = st.sidebar.selectbox(
    "Country",
    [
        "in",
        "us",
        "gb",
        "au",
        "ca",
        "de",
        "fr",
        "jp"
    ]
)

category = st.sidebar.selectbox(
    "Category",
    [
        "top",
        "business",
        "entertainment",
        "health",
        "science",
        "sports",
        "technology",
        "world",
        "politics"
    ]
)

keyword = st.sidebar.text_input(
    "Search Keyword",
    placeholder="AI, Cricket, Tesla..."
)

num_articles = st.sidebar.slider(
    "Number of Articles",
    min_value=5,
    max_value=50,
    value=10
)

if st.sidebar.button("Refresh News"):
    st.cache_data.clear()

# =====================================
# TITLE
# =====================================

st.title("📰 Real-Time News Dashboard")

st.write(
    "Filter news by country, category, and keywords."
)

# =====================================
# GET NEWS
# =====================================

data = fetch_news(
    country,
    category,
    keyword
)

if not data:
    st.error("Failed to fetch news.")
    st.stop()

articles = data.get("results", [])

if len(articles) == 0:
    st.warning("No articles found.")
    st.stop()

articles = articles[:num_articles]

# =====================================
# SUMMARY
# =====================================

st.subheader("News Summary")

summary = []

for article in articles:
    summary.append({
        "Title": article.get("title"),
        "Source": article.get("source_id"),
        "Country": country
    })

st.dataframe(
    pd.DataFrame(summary),
    use_container_width=True
)

st.markdown("---")

# =====================================
# DISPLAY ARTICLES
# =====================================

for article in articles:

    title = article.get("title", "No Title")
    description = article.get("description", "")
    image = article.get("image_url")
    link = article.get("link")
    source = article.get("source_id", "Unknown")
    pub_date = article.get("pubDate", "Unknown")

    col1, col2 = st.columns([1, 3])

    with col1:
        if image:
            st.image(image, use_container_width=True)

    with col2:
        st.subheader(title)

        st.caption(
            f"Source: {source} | Published: {pub_date}"
        )

        if description:
            st.write(description)

        st.link_button(
            "Read Full Article",
            link
        )

    st.markdown("---")

# =====================================
# FOOTER
# =====================================

st.success(f"Showing {len(articles)} articles")