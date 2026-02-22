import streamlit as st
import plotly.express as px

st.title("Weather forecast for the Next Day's")
place = st.text_input("Place: ")
days = st.slider("Forecast Day", min_value=1, max_value=5,
                help="Select the number of forecast days")
option = st.selectbox("Select data to view", 
                      ("Temperature", "Sky"))
st.subheader(f"{option} for the next {days} day in {place}")

def get_data(days):
    dates = ["2026-22-2", "2026-23-2", "2026-24-2", "2026-25-2", "2026-26-2"]
    temperature = [10, 11, 15, 12, 14]
    temperature = [days * i for i in temperature]
    return dates, temperature

d, t = get_data(days)

figure = px.line(x=d, y=t, labels={"x": "Date", "y": "Temperature (C)"})
st.plotly_chart(figure)