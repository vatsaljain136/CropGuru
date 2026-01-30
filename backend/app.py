from flask import Flask, request, jsonify, render_template
import sys
import os
import numpy as np

# This line adds the project's root directory (CropGuru) to the system's path.
# This is crucial so Python can find and import the 'predict_crop' function from the ml_model module.
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from ml_model.src.predict import predict_crop

# Initialize the Flask app and tell it where to find the HTML templates and static files.
app = Flask(__name__, template_folder='../frontend/templates', static_folder='../frontend/static')

# Route for the home page (e.g., http://127.0.0.1:5000/)
@app.route('/')
def home():
    """Renders the main HTML page."""
    return render_template('index.html')

# Route that handles the prediction logic. This is called by the JavaScript on the website.
@app.route('/predict', methods=['POST'])
def predict():
    """Receives input data from the form, makes a prediction, and returns it."""
    # Get the JSON data sent from the JavaScript
    data = request.get_json()
    
    # Create a numpy array from the data in the exact order the model expects.
    features = np.array([[
        float(data['n']),
        float(data['p']),
        float(data['k']),
        float(data['ph']),
        float(data['temperature']),
        float(data['humidity']),
        float(data['rainfall'])
    ]])

    # Call the prediction function
    recommendation = predict_crop(features)
    
    # Create a JSON response to send back to the JavaScript
    response = {
        'recommendation': recommendation.title(),
        'suggestion': f"For the given soil and climate conditions, {recommendation.title()} is the most suitable crop to cultivate."
    }

    return jsonify(response)

# This block allows you to run the app directly by running `python app.py` in the terminal.
if __name__ == '__main__':
    app.run(debug=True)