from flask import Flask, render_template, request, jsonify
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

app = Flask(__name__)

# 1. Expanded Training Data for better accuracy
texts = [
    "login user password", "buy product online", "normal request", "hello world",
    "SELECT * FROM users", "' OR 1=1 --", "<script>alert('xss')</script>", 
    "DROP TABLE students", "../../etc/passwd", "exec xp_cmdshell"
]
labels = [
    "safe", "safe", "safe", "safe",
    "attack", "attack", "attack", "attack", "attack", "attack"
]

# 2. Vectorize and Train
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(texts)
model = MultinomialNB()
model.fit(X, labels)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/check', methods=['POST'])
def check():
    try:
        data = request.get_json()
        user_input = data.get('text', '')
        
        # 3. Transform and Predict
        vec = vectorizer.transform([user_input])
        prediction = model.predict(vec)[0]
        
        return jsonify({
            "status": "🚨 Attack Detected" if prediction == "attack" else "✅ Safe",
            "input_received": user_input
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True)