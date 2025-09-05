import streamlit as st
import pandas as pd
import numpy as np

# Title of Application
st.title("Hello Streamlit")

## Display a single text

st.write("A Sample Text")

## Create a DataFrame

df = pd.DataFrame({
    'first_column': [1,2,3,4],
    'second_column': [10,20,30,40],
    'third column' : [15,20,63,55]

    })
## Display The Dataframe

st.write("Here is the Data Frame")
st.write(df)

## Create a lineChart
chart_data = pd.DataFrame(
    np.random.randn(20,4),columns = ['a','b','c','2']
)
st.scatter_chart(chart_data)