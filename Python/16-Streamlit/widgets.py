import streamlit as st
import pandas as pd

st.title("Stremalit Text Input")

name = st.text_input("give your name")

age = st.slider("Select Your age: ",0,100,15)
st.write(f"Your age is, {age}")

options = ['Python','c++','java']
choice = st.selectbox("Choose your favourite Programming Lang",options)
st.write(f"You selected  {choice}")
if name:
    st.write(f"Hello, {name} ")

    st.write(f"Name: {name}")
    st.write(f"Age: {age}")
    st.write(f"Language: {choice}")
data = {
    'Name': ['Alice',"blice","CLICE"],
    'Age' : [18,19,22],
    'City': [ 'China','ahina','bhina']
}

df = pd.DataFrame(data)
df.to_csv("sampledata.csv")
st.write(df)

uploaded_file = st.file_uploader("Choose a csv file",type="csv")

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.write(df)