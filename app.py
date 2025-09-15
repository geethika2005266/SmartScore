from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import numpy as np
import os

app = Flask(__name__)
CORS(app)

# Load model and scalers (to be implemented)
# model = joblib.load('models/model.joblib')
# scaler = joblib.load('models/scaler.joblib')

@app.route('/')
def home():
    return "SmartScore IPL Predictor API is running!"

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get data from POST request
        data = request.get_json()
        
        # TODO: Process input data and make prediction
        # This is a placeholder response
        prediction = 160  # Example prediction
        
        return jsonify({
            'status': 'success',
            'predicted_score': int(prediction)
        })
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 400

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
