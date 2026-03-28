import requests

url = 'http://localhost:8501/predict'

test_data = {
    'features': [5.1, 3.5, 1.4, 0.2]
}

response = requests.post(url, json=test_data)
print('Status Code:', response.status_code)
print('Prediction:', response.json())
