import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="COVID-19 Data Dashboard", layout="wide")

# Load dataset
df = pd.read_csv("dataset.csv")
df["Date"] = pd.to_datetime(df["Date"])

st.title("COVID-19 Data Dashboard")
st.caption("Data source: Our World in Data / JHU CSSE, via github.com/datasets/covid-19")

# Sidebar country selector
countries = sorted(df["Country"].unique())
default_idx = countries.index("India") if "India" in countries else 0
selected_country = st.sidebar.selectbox("Select a country", countries, index=default_idx)

country_df = df[df["Country"] == selected_country].sort_values("Date")

# Show dataset
st.subheader(f"Raw Data — {selected_country}")
st.write(country_df.tail(10))

# Key metrics
latest = country_df.iloc[-1]
col1, col2, col3 = st.columns(3)
col1.metric("Total Confirmed", f"{int(latest['Confirmed']):,}")
col2.metric("Total Recovered", f"{int(latest['Recovered']):,}")
col3.metric("Total Deaths", f"{int(latest['Deaths']):,}")

# Plot chart — confirmed cases trend
st.subheader("Confirmed Cases Trend")
fig, ax = plt.subplots(figsize=(10, 4))
ax.plot(country_df["Date"], country_df["Confirmed"], color="#1f77b4")
ax.set_xlabel("Date")
ax.set_ylabel("Confirmed Cases")
ax.set_title(f"Cumulative Confirmed Cases — {selected_country}")
st.pyplot(fig)

# Plot chart — deaths trend
st.subheader("Deaths Trend")
fig2, ax2 = plt.subplots(figsize=(10, 4))
ax2.plot(country_df["Date"], country_df["Deaths"], color="#d62728")
ax2.set_xlabel("Date")
ax2.set_ylabel("Deaths")
ax2.set_title(f"Cumulative Deaths — {selected_country}")
st.pyplot(fig2)

print("Dashboard Running")
