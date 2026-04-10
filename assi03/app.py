from flask import Flask, render_template, request
import tensorflow as tf
import numpy as np
from PIL import Image

# Create Flask app
app = Flask(__name__)

# 1. Load Pre-trained Model (MobileNetV2 trained on ImageNet dataset)
model = tf.keras.applications.MobileNetV2(weights='imagenet')

# Route for homepage (handles both GET and POST requests)
@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None  # Store prediction result

    # Check if form is submitted
    if request.method == "POST":
        
        # 2. Get uploaded image file from form
        file = request.files["image"]

        # Open image and resize to 224x224 (required input size for MobileNetV2)
        img = Image.open(file).resize((224, 224))
        
        # 3. Convert image to array format
        img_array = np.array(img)

        # Preprocess image (normalization as required by MobileNetV2)
        img_array = tf.keras.applications.mobilenet_v2.preprocess_input(img_array)

        # Add batch dimension (model expects shape: [batch, height, width, channels])
        img_array = np.expand_dims(img_array, axis=0)

        # 4. Make prediction using the model
        preds = model.predict(img_array)

        # Decode prediction to human-readable label
        decoded = tf.keras.applications.mobilenet_v2.decode_predictions(preds, top=1)

        # Extract the predicted class name
        prediction = decoded[0][0][1]

    # Render HTML template and pass prediction result
    return render_template("index.html", prediction=prediction)

# Run the Flask app in debug mode
if __name__ == "__main__":
    app.run(debug=True)