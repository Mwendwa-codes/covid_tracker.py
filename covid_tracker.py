import pandas as pd
import plotly.express as px
import streamlit as st

URL = "https://catalog.ourworldindata.org/garden/covid/latest/compact/compact.csv"
COUNTRIES = ["United States", "India", "Brazil", "Kenya", "China", "Italy", "United Kingdom"]

@st.cache_data(ttl=86400)  # download at most once a day
def load_data():
    cols = ["country", "location", "date", "new_cases", "total_deaths", "people_fully_vaccinated"]
    data = pd.read_csv(URL, usecols=lambda c: c in cols)
    data = data.rename(columns={"country": "location"})
    data["date"] = pd.to_datetime(data["date"])
    return data

st.set_page_config(page_title="COVID-19 Tracker", layout="wide")
st.title("COVID-19 Tracker")
st.caption("Historical data from Our World in Data. Reporting varies by country and many stopped updating.")
data = load_data()
selected = st.multiselect("Countries", sorted(data["location"].unique()), default=COUNTRIES)
filtered = data[data["location"].isin(selected)]

charts = {
    "new_cases": "Daily New Cases",
    "total_deaths": "Cumulative Deaths",
    "people_fully_vaccinated": "People Fully Vaccinated",
}
for column, title in charts.items():
    fig = px.line(filtered.dropna(subset=[column]), x="date", y=column, color="location", title=title)
    st.plotly_chart(fig)
