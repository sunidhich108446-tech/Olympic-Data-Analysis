# 🏅 Olympic Data Analysis

An interactive Streamlit web application for exploring and visualising historical Olympic Games data—covering medal tallies, overall participation trends, country-wise performance, and athlete statistics.

🔗 **Live App:** [olympic-data-analysis-sun.streamlit.app](https://olympic-data-analysis-sun.streamlit.app/)

---

## ✨ Features

- **Medal Tally:** Filter and view Olympic medal counts by year and country.
- **Overall Analysis:** Track key statistics over time including participating nations, events, and athletes.
- **Country-wise Analysis:** Explore a specific country's medal trends, top-performing sports, and leading athletes.
- **Athlete-wise Analysis:** Analyse age distributions, medal wins across sports, and physical attributes (height/weight) or gender participation trends.

---

## 🛠️ Tech Stack

- **Python**
- **Streamlit** (Web app interface & deployment)
- **Pandas & NumPy** (Data cleaning & preprocessing)
- **Matplotlib / Seaborn / Plotly** (Data visualisation)

---

## 📂 Project Structure

```text
Olympic-Data-Analysis/
├── app.py                   # Main Streamlit application
├── preprocessor.py          # Data cleaning and preprocessing logic
├── helper.py                # Helper functions for analysis and charts
├── olympicanalysis.ipynb    # Exploratory data analysis notebook
├── athlete_events.csv       # Olympic athlete events dataset
├── noc_regions.csv          # NOC to region mapping dataset
├── requirements.txt         # Python dependencies
└── .gitignore
