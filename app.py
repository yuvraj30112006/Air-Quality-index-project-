"""
Smart City Air Health Report Card
College Mini-Project - Built with standard Streamlit, Pandas, and NumPy.
No custom CSS or HTML - 100% native Streamlit widgets.
Run: streamlit run app.py
"""

from datetime import datetime, timedelta
import numpy as np
import pandas as pd
import streamlit as st

# 1. Page Title & Setup
st.set_page_config(page_title="Air Health Report Card", page_icon="🍃")

st.title("🍃 Smart City Air Health Report Card")
st.write(
    "A simple dashboard to check city air quality and daily health advisories in plain English."
)

# Safe national baseline limits (in µg/m³)
SAFE_LIMITS = {
    "PM2.5": 35.0,  # Fine particulate smoke
    "PM10": 60.0,  # Coarse dust
    "NO2": 40.0,  # Vehicle exhaust
}

# 2. Helper: Generate Dummy Data if no file uploaded
@st.cache_data
def get_demo_data():
    np.random.seed(42)
    days = 30
    today = datetime.today()
    dates = [(today - timedelta(days=i)).strftime("%Y-%m-%d") for i in range(days)][::-1]

    data = {
        "Date": dates,
        "PM2.5": np.random.uniform(15, 95, days).round(1),
        "PM10": np.random.uniform(25, 140, days).round(1),
        "NO2": np.random.uniform(15, 75, days).round(1),
        "Temperature_C": np.random.uniform(18, 36, days).round(1),
        "Wind_Speed_kmh": np.random.uniform(3, 25, days).round(1),
        "Rainfall_mm": np.random.choice([0.0, 0.0, 0.0, 4.5, 12.0], days),
    }
    return pd.DataFrame(data)

# 3. Helper: Calculate Score & Letter Grade
def get_air_grade(pm25, pm10, no2):
    # Find how many times higher each pollutant is compared to safe limits
    worst_ratio = max(
        pm25 / SAFE_LIMITS["PM2.5"],
        pm10 / SAFE_LIMITS["PM10"],
        no2 / SAFE_LIMITS["NO2"],
    )

    # Convert ratio into a 0 to 100 score
    if worst_ratio <= 1.0:
        score = int(100 - (worst_ratio * 20))
        grade = "A"
        summary = "Clean & Safe"
    elif worst_ratio <= 1.5:
        score = int(80 - ((worst_ratio - 1.0) * 30))
        grade = "B"
        summary = "Moderate"
    elif worst_ratio <= 2.2:
        score = int(65 - ((worst_ratio - 1.5) * 20))
        grade = "C"
        summary = "Unhealthy for Sensitive Groups"
    else:
        score = max(10, int(50 - ((worst_ratio - 2.2) * 15)))
        grade = "F"
        summary = "Hazardous / High Smog"

    return score, grade, summary

# 4. Sidebar Controls
st.sidebar.header("📁 Data Options")
uploaded_file = st.sidebar.file_uploader("Upload Air Quality CSV", type=["csv"])

if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file)
        st.sidebar.success("Custom CSV loaded successfully!")
    except Exception as e:
        st.sidebar.error(f"Error loading CSV: {e}")
        df = get_demo_data()
else:
    df = get_demo_data()
    st.sidebar.info("Using built-in 30-day demo telemetry.")

# Slider to pick which day from the dataset to analyze
selected_index = st.sidebar.slider(
    "Select Day to Inspect", 0, len(df) - 1, len(df) - 1
)
current_data = df.iloc[selected_index]
st.sidebar.write(f"Inspecting date: **{current_data['Date']}**")

# Extract today's variables
pm25 = float(current_data["PM2.5"])
pm10 = float(current_data["PM10"])
no2 = float(current_data["NO2"])
temp = float(current_data.get("Temperature_C", 25.0))
wind = float(current_data.get("Wind_Speed_kmh", 10.0))
rain = float(current_data.get("Rainfall_mm", 0.0))

score, grade, summary = get_air_grade(pm25, pm10, no2)

st.divider()

# 5. Top Metrics Display
col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Health Grade", grade, help="A: Good, B: Moderate, C: Unhealthy, F: Hazardous")
col2.metric("Air Score", f"{score} / 100")
col3.metric("PM2.5", f"{pm25} µg/m³", delta=f"{round(pm25 - SAFE_LIMITS['PM2.5'], 1)} vs Safe", delta_color="inverse")
col4.metric("PM10", f"{pm10} µg/m³", delta=f"{round(pm10 - SAFE_LIMITS['PM10'], 1)} vs Safe", delta_color="inverse")
col5.metric("NO₂", f"{no2} µg/m³", delta=f"{round(no2 - SAFE_LIMITS['NO2'], 1)} vs Safe", delta_color="inverse")

st.caption(f"Status for **{current_data['Date']}**: **{summary}**")

st.divider()

# 6. Good vs Bad Verdicts (Using native Streamlit callouts)
st.subheader("📋 Daily Health Advisories")

left_col, right_col = st.columns(2)

with left_col:
    st.write("**🏃 Outdoor Fitness & Sports**")
    if grade in ["A", "B"]:
        st.success("Safe for outdoor running, walking, and school sports.")
    elif grade == "C":
        st.warning("Light exercise is okay. Avoid strenuous cardio outdoors.")
    else:
        st.error("Avoid outdoor exercise. High risk of throat and lung irritation.")

    st.write("**🪟 Home Ventilation**")
    if grade in ["A", "B"]:
        st.success("Windows can stay open. Airflow will keep rooms fresh.")
    elif grade == "C":
        st.warning("Open windows only during midday when wind clears smoke.")
    else:
        st.error("Keep windows closed to prevent dust from entering rooms.")

with right_col:
    st.write("**👶 Vulnerable Groups (Kids, Elderly, Asthma)**")
    if grade == "A":
        st.success("Air is clean. No special precautions needed.")
    elif grade in ["B", "C"]:
        st.warning("People with asthma should keep inhalers nearby.")
    else:
        st.error("High risk. Stay indoors or wear an N95 mask outside.")

    st.write("**🌦️ Weather Impact**")
    if rain > 1.0:
        st.info(f"Rain ({rain} mm) is helping wash dust and particles out of the air.")
    elif wind > 14.0:
        st.info(f"Wind ({wind} km/h) is helping blow away vehicle fumes.")
    elif wind < 6.0 and temp < 18.0:
        st.warning("Cold, still air is trapping pollution close to street level.")
    else:
        st.info("Weather conditions are normal with no extreme dispersal effects.")

st.divider()

# 7. The Culprit Breakdown
st.subheader("🔍 Pollutant Breakdown vs. Safe Limits")

culprit_df = pd.DataFrame({
    "Pollutant": ["PM2.5 (Fine Smoke)", "PM10 (Dust)", "NO2 (Traffic Exhaust)"],
    "Current Level": [pm25, pm10, no2],
    "Safe Limit": [SAFE_LIMITS["PM2.5"], SAFE_LIMITS["PM10"], SAFE_LIMITS["NO2"]],
    "Percent of Safe Limit": [
        round((pm25 / SAFE_LIMITS["PM2.5"]) * 100, 1),
        round((pm10 / SAFE_LIMITS["PM10"]) * 100, 1),
        round((no2 / SAFE_LIMITS["NO2"]) * 100, 1),
    ]
})

c_col1, c_col2 = st.columns([1, 1])

with c_col1:
    st.write("Comparison against national safety thresholds:")
    st.dataframe(culprit_df[["Pollutant", "Current Level", "Safe Limit", "Percent of Safe Limit"]], use_container_width=True)

    worst_pollutant = culprit_df.sort_values(by="Percent of Safe Limit", ascending=False).iloc[0]
    if worst_pollutant["Percent of Safe Limit"] > 100:
        st.error(f"Main issue: **{worst_pollutant['Pollutant']}** is at **{worst_pollutant['Percent of Safe Limit']}%** of its safe limit.")
    else:
        st.success("All monitored pollutants are within safe guidelines.")

with c_col2:
    st.write("**Pollution Ratio (% of Safe Limit)**")
    # Built-in Streamlit bar chart
    chart_data = culprit_df.set_index("Pollutant")[["Percent of Safe Limit"]]
    st.bar_chart(chart_data)

# 8. Historical Trends & Table
with st.expander("📈 View 30-Day Trend & Dataset"):
    chart_view = df.copy()
    chart_view["Date"] = pd.to_datetime(chart_view["Date"])
    st.line_chart(chart_view.set_index("Date")[["PM2.5", "PM10", "NO2"]])
    st.dataframe(df)

# Viva Explanation Notes
with st.expander("ℹ️ Project Viva Reference Notes"):
    st.write("""
    - **Grade A (80-100)**: All pollutants well below safe limits.
    - **Grade B (65-79)**: Minor pollution; safe for the general public.
    - **Grade C (50-64)**: Noticeable haze; children and asthma patients should take care.
    - **Grade F (< 50)**: High pollution levels; masks and indoor activity recommended.
    - **Libraries**: Python, Streamlit, Pandas, NumPy.
    """)