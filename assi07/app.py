from flask import Flask, render_template, request, jsonify
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

# 1. Dataset
products = [
    {"id": 1, "name": "High performance Gaming Laptop electronics"},
    {"id": 2, "name": "Smartphone mobile android electronics"},
    {"id": 3, "name": "Wireless noise cancelling headphones"},
    {"id": 4, "name": "Men formal cotton shirt clothing"},
    {"id": 5, "name": "Blue slim fit denim jeans clothing"},
    {"id": 6, "name": "Warm winter jacket clothing"}
]

# 2. AI Setup: Prepare the "Knowledge Base"
# We extract just the names to train the vectorizer
texts = [p["name"] for p in products]
vectorizer = TfidfVectorizer()
# This creates a mathematical matrix where each word is a coordinate
tfidf_matrix = vectorizer.fit_transform(texts)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/search', methods=['POST'])
def search():
    try:
        # Get the JSON data from the browser
        data = request.get_json()
        if not data or 'query' not in data:
            return jsonify([])

        user_query = data['query']
        if not user_query.strip():
            return jsonify([])

        # 3. AI Logic: Transform query into the same coordinate system
        query_vec = vectorizer.transform([user_query])

        # 4. Calculate "Distance": How close is the query to each product?
        # Returns a list of scores between 0 and 1
        similarity_scores = cosine_similarity(query_vec, tfidf_matrix).flatten()

        # 5. Ranking: Get indices of products from highest score to lowest
        ranked_indices = similarity_scores.argsort()[::-1]

        results = []
        for i in ranked_indices:
            # Only include products that have some match (> 0)
            if similarity_scores[i] > 0:
                results.append(products[i])

        return jsonify(results[:3]) # Return top 3 matches

    except Exception as e:
        print(f"Error occurred: {e}")
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)