import streamlit as st
import pandas as pd
import numpy as np

# Page Configuration
st.set_page_config(page_title="Solar Sales & Generation Estimator", layout="wide")

st.title("☀️ Smart Solar Estimation & Grid Selling Portal")

# --- SIDEBAR INPUTS ---
st.sidebar.header("📍 Location & Placement")

# Country Dropdown
country_list = ["Pakistan", "India", "UAE", "Saudi Arabia", "USA", "UK", "Australia"]
selected_country = st.sidebar.selectbox("Select Country", options=country_list)

# Degrees (Latitude/Tilt) - Slider is better for degrees
tilt_degree = st.sidebar.slider("Panel Tilt Angle (Degrees)", 0, 90, 30)
longitude = st.sidebar.number_input("Longitude", value=72.82, format="%.2f")

st.sidebar.header("🏗️ Hardware Specifications")

# Standard Panel Wattage Dropdown
standard_watts = [330, 450, 545, 580, 650]
panel_wattage = st.sidebar.selectbox("Panel Wattage (Standard Watts)", options=standard_watts)

num_panels = st.sidebar.number_input("Number of Panels", min_value=1, value=10)

# --- MAIN PAGE CALCULATIONS ---
col1, col2 = st.columns(2)

with col1:
    st.subheader("☀️ Environment")
    sun_hours = st.slider("Daily Average Sunlight Hours", 1.0, 12.0, 5.5)
    direction = st.selectbox("Panel Direction", ["South (Ideal)", "North", "East", "West"])

with col2:
    st.subheader("💰 Commercials")
    unit_selling_price = st.number_input("Selling Price to Grid (Per Unit PKR/Rate)", min_value=1.0, value=40.0)
    current_load = st.number_input("Your Daily House Load (Units/kWh)", min_value=0.0, value=12.0)

# Math Logic
efficiency_factor = 0.82 # System losses
direction_mod = 1.0 if "South" in direction else 0.75

total_capacity_kw = (num_panels * panel_wattage) / 1000
daily_gen_units = total_capacity_kw * sun_hours * efficiency_factor * direction_mod
monthly_gen = daily_gen_units * 30

# Net Metering / Selling Logic
units_to_sell = max(0.0, daily_gen_units - current_load)
daily_revenue = units_to_sell * unit_selling_price
monthly_revenue = daily_revenue * 30

# --- DISPLAY RESULTS ---
st.divider()
st.header(f"Results for {selected_country}")

m1, m2, m3 = st.columns(3)
m1.metric("Total System Size", f"{total_capacity_kw:.2f} kW")
m2.metric("Daily Generation", f"{daily_gen_units:.2f} Units")
m3.metric("Monthly Grid Export", f"{units_to_sell * 30:.1f} Units")

st.success(f"💸 Aap monthly takreeban **{monthly_revenue:,.0f}** ki bijli grid ko sell kar sakte hain.")

# --- GRAPH ---
st.subheader("📈 Energy Balance: Generation vs Load")
chart_data = pd.DataFrame({
    "Category": ["Daily Generation", "Daily Load", "Export (Selling)"],
    "Units (kWh)": [daily_gen_units, current_load, units_to_sell]
})
st.bar_chart(data=chart_data, x="Category", y="Units (kWh)")

st.info(f"Note: {tilt_degree}° tilt aur {direction} direction ke mutabiq optimal result calculate kiya gaya hai.")
