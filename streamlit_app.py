import streamlit as st
import pandas as pd
import numpy as np

# 1. Set the title of the web app
st.title("My Simple Streamlit App 🎈")

# 2. Add some simple text
st.write("This is a basic web application built with Streamlit.")

# 3. Create an interactive text input
name = st.text_input("What is your name?", "Guest")
st.success(f"Hello, {name}! Welcome to the app.")

# 4. Create an interactive slider
st.subheader("Interactive Data Generation")
st.write("Use the slider below to change the amount of data in the chart.")

number_of_points = st.slider("Select number of data points:", min_value=10, max_value=100, value=50)

# 5. Generate and display a chart based on the slider input
# We'll generate some random data using numpy and pandas
chart_data = pd.DataFrame(
    np.random.randn(number_of_points, 3),
    columns=['Metric A', 'Metric B', 'Metric C']
)

st.line_chart(chart_data)

# 6. Add a fun balloon effect when a button is clicked
if st.button("Click for a surprise!"):
    st.balloons()