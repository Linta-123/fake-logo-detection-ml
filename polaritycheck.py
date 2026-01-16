
def predictsenti(text_to_analyze):
    import nltk
    from nltk.sentiment import SentimentIntensityAnalyzer

    # Download the VADER lexicon (needed for SentimentIntensityAnalyzer)
    nltk.download('vader_lexicon')

    def analyze_sentiment(text):
        sia = SentimentIntensityAnalyzer()
        sentiment_scores = sia.polarity_scores(text)

        # The compound score ranges from -1 (most negative) to 1 (most positive)
        compound_score = sentiment_scores['compound']

        if compound_score >= 0.05:
            return 'Positive'
        elif compound_score <= -0.05:
            return 'Negative'
        else:
            return 'Neutral'

    # Example usage:
    
    sentiment = analyze_sentiment(text_to_analyze)

    # print(f"Sentiment: {sentiment}")
    return sentiment

# text_to_analyze = "Its a not a bad guy"
