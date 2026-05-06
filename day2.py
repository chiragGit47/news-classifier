from transformers import pipeline

# Load a pre-trained sentiment analysis model
classifier = pipeline("sentiment-analysis")

# Classify text
texts = [
    "I love this movie!",
    "This is terrible",
    "It's okay, nothing special"
]

for text in texts:
    result = classifier(text)
    print(f"Text: {text}")
    print(f"Label: {result[0]['label']}, Score: {result[0]['score']:.3f}\n")