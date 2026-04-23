from transformers import pipeline

# Load a pre-trained sentiment analysis model
sentiment_analyzer = pipeline("sentiment-analysis")

# Sample user reviews
reviews = [
    "This product is amazing! I love it.",
    "Worst purchase ever. Completely disappointed.",
    "It's okay, but could be better.",
    "Absolutely fantastic! Highly recommend.",
    "Not worth the price. Waste of money."
]

# Analyze sentiment of each review
for review in reviews:
    result = sentiment_analyzer(review)[0]
    
    print(f"Review: {review}")
    print(f"Sentiment: {result['label']} (Score: {result['score']:.4f})\n")