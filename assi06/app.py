from flask import Flask, render_template, request, jsonify
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

# 1. Database (Mock data)
products = [
    {"id": 1, "name": "Laptop high performance electronics"},
    {"id": 2, "name": "Smartphone mobile electronics"},
    {"id": 3, "name": "Wireless headphones electronics"},
    {"id": 4, "name": "Men shirt clothing"},
    {"id": 5, "name": "Blue jeans clothing"},
    {"id": 6, "name": "Winter jacket clothing"}
]

# 2. AI Pre-processing
# Convert product names into a numerical matrix
product_texts = [p["name"] for p in products]
vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(product_texts)

@app.route('/')
def home():
    return render_template('index.html', products=products)

@app.route('/recommend', methods=['POST'])
def recommend():
    data = request.json
    product_id = data.get('id')
    
    # Find the index of the product in our list
    idx = next((i for i, item in enumerate(products) if item["id"] == product_id), None)
    
    if idx is None:
        return jsonify([])

    # 3. Similarity Calculation
    # Compare the selected product's vector against the entire matrix
    cosine_sim = cosine_similarity(tfidf_matrix[idx], tfidf_matrix)
    
    # Get scores and sort them (highest similarity first)
    # [0] is used because similarity returns a 2D array
    sim_scores = list(enumerate(cosine_sim[0]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)

    # 4. Filter Results
    # Skip the first one (index 0) because it's the product itself
    top_indices = [i[0] for i in sim_scores[1:4]]
    recommendations = [products[i] for i in top_indices]

    return jsonify(recommendations)

if __name__ == '__main__':
    app.run(debug=True)