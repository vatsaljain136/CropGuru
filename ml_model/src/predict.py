import joblib
import os

def predict_crop(data):
    """Predicts the best crop to grow using the saved model."""
    # Construct the path to the saved model
    model_path = os.path.join(os.path.dirname(__file__), 'crop_recommendation_model.pkl')
    try:
        model = joblib.load(model_path)
    except FileNotFoundError:
        print(f"Error: The model file 'crop_recommendation_model.pkl' was not found.")
        return "Error: Model not found."

    # The input 'data' must be a 2D array, e.g., [[90, 42, 43, 6.5, 20.8, 82, 202]]
    prediction = model.predict(data)
    
    # The output of predict() is an array (e.g., ['Rice']), so we return the first item.
    return prediction[0]