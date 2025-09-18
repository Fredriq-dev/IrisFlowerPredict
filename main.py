import joblib as jb
import streamlit as st
# Streamlit is a demo data visualization library for machine learning practioners, but it is not optimal

model = jb.load('flowerClassifier.pkl')

st.title('My app')
st.write('Enter flower measurement to predict the iris species')

sepal_length = st.number_input('Enter sepal length')
sepal_width = st.number_input('Enter sepal width')
petal_length = st.number_input('Enter petal length')
petal_width = st.number_input('Enter petal width')

if st.button('Predict'):
    newData = [[sepal_length, sepal_width, petal_length, petal_width]]
    prediction = model.predict(newData)
    #st.write(prediction)
    if prediction == 0:
        st.success('The predicted class is Setosa')
    elif prediction == 1:
        st.success('The predicted class is Versicolor')
    else:
        st.success('The predicted class is Virginica')
