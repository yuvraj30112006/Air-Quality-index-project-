# Smart City Air Health Report Card & AQI Analyzer

An end-to-end data analytics and visualization application that transforms raw urban environmental datasets (`PM2.5`, `PM10`, `NO2`, and weather metrics) into standardized **A–F health grades**, plain-English public advisories, and interactive visual trend breakdowns.

---

## Key Features

- **Structured Data Ingestion & Validation:** Processes multi-variable urban air quality CSV files and includes a schema-compatible Python data generator for testing.
- **Algorithmic Health Scoring Engine:** Evaluates raw pollutant concentrations against standard air quality thresholds to output clear A–F health grades and actionable health advisories.
- **Exploratory Data Analysis (EDA):** Supports multi-case comparative studies across urban air quality scenarios to highlight correlations between weather conditions and pollution spikes.
- **Interactive Analytics Dashboard:** Built with Streamlit so users can upload CSV datasets, inspect live report cards, and explore pollutant distributions and trends.

---

## Tech Stack

- **Language:** Python
- **Data Processing & Analysis:** Pandas, NumPy
- **Data Visualization:** Matplotlib, Seaborn
- **Web Dashboard:** Streamlit

---

## Project Structure

```text
smart-city-air-health-report-card/
├── app.py                  # Main Streamlit dashboard application
├── data_generator.py       # Synthetic/schema-compatible dataset generator
├── data/                   # Sample urban air quality CSV datasets
├── requirements.txt        # Python dependencies
├── .gitignore              # Ignored files and folders
└── README.md               # Project documentation
```

---

## Getting Started

### 1. Clone the repository
```bash
git clone [https://github.com/](https://github.com/)<your-username>/smart-city-air-health-report-card.git
cd smart-city-air-health-report-card
```

### 2. Create a virtual environment (recommended)
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit app
```bash
streamlit run app.py
```

---

## Author

**Yuvraj Kumawat**  
B.Tech CSE (AI & ML) | Aspiring Data Scientist & Data Engineer  
- LinkedIn: [linkedin.com/in/yuvraj-kumawat-b16a3a316](https://linkedin.com/in/yuvraj-kumawat-b16a3a316)
- Email: yuvrajkumawat999@gmail.com
