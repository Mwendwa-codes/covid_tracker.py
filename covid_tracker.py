
import pandas as pd
import plotly.express as px
import requests
from io import StringIO

# Load global COVID-19 data from Our World in Data
url = "https://covid.ourworldindata.org/data/owid-covid-data.csv"
print("Fetching data from Our World in Data...")
response = requests.get(url)
data = pd.read_csv(StringIO(response.text))
print("Data fetched and loaded.")

# Countries to visualize
countries = ['United States', 'India', 'Brazil', 'Kenya','China','Italy','United Kingdom']
filtered = data[data['location'].isin(countries)]
filtered['date'] = pd.to_datetime(filtered['date'])

# Line chart: Daily new cases
fig1 = px.line(
    filtered,
    x='date',
    y='new_cases',
    color='location',
    title='📊 Daily New COVID-19 Cases',
    labels={'date': 'Date', 'new_cases': 'New Cases'},
    template='plotly_dark'
)
fig1.show()

# Line chart: Cumulative deaths
fig2 = px.line(
    filtered,
    x='date',
    y='total_deaths',
    color='location',
    title='💀 Cumulative COVID-19 Deaths',
    labels={'date': 'Date', 'total_deaths': 'Total Deaths'},
    template='plotly_dark'
)
fig2.show()

# Line chart: Fully vaccinated people
fig3 = px.line(
    filtered,
    x='date',
    y='people_fully_vaccinated',
    color='location',
    title='💉 People Fully Vaccinated Over Time',
    labels={'date': 'Date', 'people_fully_vaccinated': 'Fully Vaccinated'},
    template='plotly_dark'
)
fig3.show()
