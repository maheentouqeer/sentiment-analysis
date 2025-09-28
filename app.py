import streamlit as st

# Basic rule-based word lists
positive_words = ["good", "great", "excellent", "happy", "awesome", "love", "amazing", "nice", "fantastic", "wonderful"]
negative_words = ["bad", "terrible", "horrible", "sad", "angry", "worst", "hate", "awful", "disappointing", "poor"]

# Emoji and color map
sentiment_styles = {
    "Positive": {"emoji": "😊", "color": "#d4edda"},
    "Negative": {"emoji": "😠", "color": "#f8d7da"},
    "Neutral": {"emoji": "😐", "color": "#fff3cd"},
}

# Title
st.title("💬 Sentiment Analysis App (Rule-Based)")

# Input
user_input = st.text_area("Enter your text:", height=150)

# Calculate only if button is clicked
analyze_button = st.button("Analyze Sentiment", key="analyze")

if analyze_button:
    if user_input.strip() != "":
        words = user_input.lower().split()
        pos_count = sum(1 for word in words if word in positive_words)
        neg_count = sum(1 for word in words if word in negative_words)

        total_sentiment_words = pos_count + neg_count
        if total_sentiment_words == 0:
            sentiment = "Neutral"
            confidence = 100
        elif pos_count > neg_count:
            sentiment = "Positive"
            confidence = round((pos_count / total_sentiment_words) * 100, 2)
        elif neg_count > pos_count:
            sentiment = "Negative"
            confidence = round((neg_count / total_sentiment_words) * 100, 2)
        else:
            sentiment = "Neutral"
            confidence = 50

        # Display result
        style = sentiment_styles[sentiment]
        st.markdown(
            f"""
            <div style='background-color: {style["color"]}; padding: 20px; border-radius: 10px; text-align: center;'>
                <h2>{style["emoji"]} Sentiment: {sentiment}</h2>
                <p><strong>Confidence:</strong> {confidence}%</p>
            </div>
            """,
            unsafe_allow_html=True
        )
    else:
        st.warning("⚠️ Please enter some text to analyze.")
