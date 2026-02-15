import streamlit as st
import requests
from langchain.chat_models import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain.schema import HumanMessage

# -----------------------------
# Set your OpenAI API key here
# -----------------------------
OPENAI_API_KEY = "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"  # Replace with your OpenAI key

# -----------------------------
# Streamlit UI
# -----------------------------
st.set_page_config(page_title="Trip Planner Agent", page_icon="🌏")
st.title("🌏 Trip Planner Agent")

# User Input
city = st.text_input("Enter City Name:")
days = st.number_input("Number of Days:", min_value=1, max_value=10)
month = st.selectbox("Month of Travel:", ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"])

# -----------------------------
# Weather API Function
# -----------------------------
def get_weather(city):
    api_key = "YOUR_OPENWEATHER_API_KEY"  # Replace with your OpenWeather API key
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    data = requests.get(url).json()
    if "weather" in data:
        return f"{data['weather'][0]['description'].title()}, Temp: {data['main']['temp']}°C"
    else:
        return "Weather data not found"

# Show current weather
if city:
    weather_info = get_weather(city)
    st.write("### Current Weather:")
    st.write(weather_info)

# -----------------------------
# Mock Flights & Hotels
# Replace with real APIs if available
# -----------------------------
flights = [
    {"Airline": "Air India", "Price": "$450"},
    {"Airline": "Japan Airlines", "Price": "$470"}
]

hotels = [
    {"Hotel Name": "Hotel Tokyo", "Price": "$120/night"},
    {"Hotel Name": "Shinjuku Stay", "Price": "$150/night"}
]

if city:
    st.write("### Flight Options:")
    for f in flights:
        st.write(f"{f['Airline']} → {f['Price']}")
    st.write("### Hotel Options:")
    for h in hotels:
        st.write(f"{h['Hotel Name']} → {h['Price']}")

# -----------------------------
# LLM Trip Plan
# -----------------------------
if city:
    llm = ChatOpenAI(
        model_name="gpt-4",
        temperature=0.7,
        openai_api_key=OPENAI_API_KEY
    )

    # Create prompt text
    prompt_text = f"""
    Plan a {days}-day trip to {city} in {month}.
    Include cultural & historic significance.
    Current weather: {weather_info}.
    Suggest travel dates, flights, hotels, and day-wise plan.
    """

    # Pass as HumanMessage
    response = llm([HumanMessage(content=prompt_text)])

    st.write("### Trip Plan:")
    st.write(response[0].content)
