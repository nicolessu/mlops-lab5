import streamlit as st
import requests

st.title('🌸 Iris Flower Prediction')

st.write('Enter the flower measurements below:')

sepal_length = st.slider('Sepal Length', 4.0, 8.0, 5.1)
sepal_width = st.slider('Sepal Width', 2.0, 5.0, 3.5)
petal_length = st.slider('Petal Length', 1.0, 7.0, 1.4)
petal_width = st.slider('Petal Width', 0.1, 2.5, 0.2)

if st.button('Predict'):
    url = 'https://iris-app-755472454339.us-central1.run.app/predict'
    data = {'features': [sepal_length, sepal_width, petal_length, petal_width]}
    response = requests.post(url, json=data)
    prediction = response.json()['prediction']
    st.success(f'Prediction: {prediction}')
