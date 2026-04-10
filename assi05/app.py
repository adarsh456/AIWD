from flask import Flask, render_template, request, jsonify 
from textblob import TextBlob 
 
app = Flask(__name__) 
 
@app.route('/') #rout mtlb door
def index(): # use to find html in template and show 
    return render_template('index.html') 
 
@app.route('/analyze', methods=['POST']) # eska mtlb hai ki analyse function adn mehtod date lana
#this door is locked unless you are bringing data
def analyze(): 
    # Extract data from the incoming JSON request
    data = request.get_json()
    comment = data.get('text', '') 
    
    # Brain: TextBlob processes the sentiment
    analysis = TextBlob(comment) 
    polarity = analysis.sentiment.polarity 
 
    if polarity > 0: 
        sentiment = "Positive " 
    elif polarity < 0: 
        sentiment = "Negative " 
    else: 
        sentiment = "Neutral " 
 
    return jsonify({'sentiment': sentiment, 'score': polarity}) 
 
if __name__ == '__main__': 
    app.run(debug=True)