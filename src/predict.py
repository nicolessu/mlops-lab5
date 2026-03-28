import pickle
import numpy as np

def load_model():
    with open('../model/model.pkl', 'rb') as f:
        model = pickle.load(f)
    return model

def predict(features):
    model = load_model()
    features = np.array(features).reshape(1, -1)
    prediction = model.predict(features)
    classes = ['setosa', 'versicolor', 'virginica']
    return classes[prediction[0]]
