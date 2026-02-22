import streamlit as st

st.title("Weather forecast for the Next Day's")
place = st.text_input("Place: ")
days = st.slider("Forecast Day", min_value=1, max_value=5,
                help="Select the number of forecast days")
option = st.selectbox("Select data to view", 
                      ("Temperature", "Sky"))
st.subheader(f"{option} for the next {days} day in {place}")