import pickle
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier

def train_model():
    iris = load_iris()
    X, y = iris.data, iris.target
    model = RandomForestClassifier()
    model.fit(X, y)
    with open('../model/model.pkl', 'wb') as f:
        pickle.dump(model, f)
    print("Model trained and saved!")

if __name__ == '__main__':
    train_model()
