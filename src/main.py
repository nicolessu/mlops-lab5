from flask import Flask, request, jsonify
from predict import predict

app = Flask(__name__)

@app.route('/')
def home():
    return "Iris Prediction API is running!"

@app.route('/predict', methods=['POST'])
def make_prediction():
    data = request.get_json()
    features = data['features']
    result = predict(features)
    return jsonify({'prediction': result})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8501, debug=True)
