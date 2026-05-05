# COVID-19 Tracker

A Python script to visualize global COVID-19 data for selected countries using interactive Plotly charts.

## Objectives

- Fetch up-to-date COVID-19 data from [Our World in Data](https://ourworldindata.org/coronavirus).
- Visualize daily new cases, cumulative deaths, and vaccination progress for selected countries.
- Provide clear, interactive visualizations for data analysis and insights.

## Tools and Libraries Used

- Python 3.13
- [pandas](https://pandas.pydata.org/)
- [plotly](https://plotly.com/python/)
- [requests](https://docs.python-requests.org/)

## How to Run the Project

1. **Clone the repository:**
   ```bash
   git clone https://github.com/architectPhilemon/covid_tracker.py.git
   cd covid_tracker.py
   ```

2. **Install dependencies:**
   ```bash
   pip install pandas plotly requests
   ```

3. **Run the script:**
   ```bash
   python covid_tracker.py
   ```

   The script will fetch the latest data and display three interactive charts in your browser:
   - Daily new COVID-19 cases
   - Cumulative COVID-19 deaths
   - People fully vaccinated over time

## Insights & Reflections

- The dashboard provides a quick overview of COVID-19 trends for the United States, India, Brazil, and Kenya.
- Interactive charts help compare the pandemic’s impact and vaccination progress across regions.
- This project demonstrates the power of Python for data analysis and visualization.

---

**Note:**  
If you want to visualize other countries, edit the `countries` list in `covid_tracker.py`.
