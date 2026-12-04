# Sentiment analysis using machine learning

# 1. Import dataset
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# 2. Convert text into numerical features
texts = [
    "I love this movie",
    "This product is amazing",
    "I hate this service",
    "Very bad experience"
]

labels = ["Positive", "Positive", "Negative", "Negative"]

vectorizer = CountVectorizer()

X = vectorizer.fit_transform(texts)

# 3. Train a classifier
model = MultinomialNB()
model.fit(X, labels)

# 4. Predict sentiment
test = vectorizer.transform(["This movie is amazing"])
prediction = model.predict(test)
print("Predicted Sentiment:", prediction[0])
