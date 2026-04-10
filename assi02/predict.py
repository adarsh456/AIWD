import pickle
import sys
import json

# Load the saved files
model = pickle.load(open("spam_model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

# Get the input message from Node.js argument
msg = sys.argv[1]

# Predict
vec = vectorizer.transform([msg])
label = model.predict(vec)[0]

# Output the result as JSON string
print(json.dumps({"result": label}))