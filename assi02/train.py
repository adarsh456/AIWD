import pandas as pd
import pickle
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Load data
data = pd.read_csv("dataset.txt", sep="\t", header=None, names=["label", "message"])

# Vectorize (Turn text into numbers)
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(data["message"])
y = data["label"]

# Train
model = MultinomialNB()
model.fit(X, y)

# Save the "Brain" and the "Dictionary"
pickle.dump(model, open("spam_model.pkl", "wb"))
pickle.dump(vectorizer, open("vectorizer.pkl", "wb"))
print("Done: Model and Vectorizer saved!")