\# Bundesliga Match Intelligence ⚽



\### Elo Ratings, Match Predictions, Season Simulations \& Home Advantage Analysis



\[!\[Live App](https://img.shields.io/badge/Streamlit-Live%20Dashboard-red?logo=streamlit)](https://bundesliga-match-intelligence-9cfd3oo29ypyfmv74uc597.streamlit.app/)

\[!\[Python](https://img.shields.io/badge/Python-3.13-blue?logo=python)](https://www.python.org/)

\[!\[PostgreSQL](https://img.shields.io/badge/Database-PostgreSQL-blue?logo=postgresql)](https://www.postgresql.org/)



\## 🚀 Live Dashboard



\*\*Explore the project:\*\*  

https://bundesliga-match-intelligence-9cfd3oo29ypyfmv74uc597.streamlit.app/



\## 📌 Project Overview



Bundesliga Match Intelligence is an end-to-end football analytics project that analyzes historical match data from the German Bundesliga (1. Bundesliga and 2. Bundesliga).



The project uses football match data from OpenLigaDB covering the 2010/11 to 2025/26 seasons.



It combines data engineering, SQL analytics, statistical analysis, Elo rating calculations, machine learning, and Monte Carlo simulations to explore team performance, match outcomes, scoring patterns, and season probabilities.



\## 🎯 Project Objectives



\- Analyze historical Bundesliga match results.

\- Compare the performance of the two leagues.

\- Calculate team Elo ratings over time.

\- Predict match outcomes using machine learning.

\- Simulate league seasons using Monte Carlo methods.

\- Investigate home advantage.

\- Analyze goals, scorelines, and team performance.

\- Build an interactive dashboard using Streamlit.



\## 📊 Dataset



\*\*Data Source:\*\* \[OpenLigaDB API](https://www.openligadb.de/)



| Description | Records |

|---|---:|

| Historical matches | 9,792 |

| Goal records | 27,983 |

| Unique teams | 55 |

| Seasons | 16 |

| Leagues | 2 |



The dataset includes match results, teams, scores, match dates, goal events, and venue information.



\## 🛠️ Technologies Used



\- \*\*Python:\*\* Data processing and analysis

\- \*\*Pandas \& NumPy:\*\* Data manipulation

\- \*\*PostgreSQL:\*\* Database management

\- \*\*SQL:\*\* Analytical queries

\- \*\*Scikit-learn:\*\* Machine learning

\- \*\*Elo Rating System:\*\* Team strength estimation

\- \*\*Monte Carlo Simulation:\*\* Season outcome simulations

\- \*\*Matplotlib \& Plotly:\*\* Data visualization

\- \*\*Streamlit:\*\* Interactive dashboard

\- \*\*Git \& GitHub:\*\* Version control and project hosting



\## 📈 Key Features



\### 1. Data Overview

Explore match records, goal records, teams, leagues, and seasons.



\### 2. Elo Ratings

Calculate team strength ratings and visualize historical Elo trends.



\### 3. Match Predictions

Predict home wins, draws, and away wins using an Elo-based Logistic Regression model.



\- Test accuracy: 47.22%

\- Time-ordered training and testing split.

\- Class-balanced model to improve outcome classification.



\### 4. Monte Carlo Simulation

Run 10,000 simulations to estimate:

\- League title probabilities.

\- Top-four probabilities.

\- Relegation probabilities.



The simulation uses the completed 2025/26 season fixtures as a retrospective counterfactual analysis.



\### 5. Home Advantage Analysis

Compare home-win percentages between Bundesliga and 2. Bundesliga.



\### 6. Team Performance Analysis

Explore wins, draws, losses, goals scored, goals conceded, and points.



\### 7. Season-wise League Comparison

Compare average goals per match across seasons and leagues.



\### 8. Season-wise Standings

Explore historical league tables and team positions.



\### 9. Goal and Scoreline Analysis

Analyze goal distributions, scoreline frequencies, biggest victories, highest-scoring matches, and half-wise goal patterns.



\## 📁 Project Structure



```text

Bundesliga-Match-Intelligence/

│

├── app/

│   └── app.py

│

├── data/

│   ├── raw/

│   └── processed/

│

├── models/

│   └── bundesliga\_elo\_prediction\_model.pkl

│

├── notebooks/

│   └── 01\_Project\_Setup\_and\_API\_Exploration.ipynb

│

├── sql/

│   └── schema.sql

│

├── requirements.txt

├── .gitignore

└── README.md

```



\## ⚙️ Installation and Setup



\### 1. Clone the repository



```bash

git clone https://github.com/ritikashetye189/Bundesliga-Match-Intelligence.git

```



\### 2. Navigate to the project directory



```bash

cd Bundesliga-Match-Intelligence

```



\### 3. Create a virtual environment



```bash

python -m venv venv

```



\### 4. Activate the virtual environment



Windows:



```bash

venv\\Scripts\\activate

```



\### 5. Install dependencies



```bash

pip install -r requirements.txt

```



\### 6. Run the Streamlit application



```bash

streamlit run app/app.py

```



The application will open in your browser.



\## 🗄️ Database



The project uses PostgreSQL for storing and analyzing structured football data.



The database includes tables for:



\- Leagues

\- Teams

\- Venues

\- Matches

\- Goals

\- Elo ratings

\- Simulation results

\- Data quality results

\- ETL execution logs



Database credentials are managed separately through environment variables and are not included in this repository.



\## 📌 Key Findings



\- Home teams won approximately 44% of matches across the analyzed dataset.

\- Bundesliga home-win percentage: 44.69%.

\- 2. Bundesliga home-win percentage: 43.36%.

\- Bayern Munich achieved the highest final Elo rating in the analysis.

\- The Elo-based prediction model achieved 47.22% test accuracy.

\- Monte Carlo simulations were used to estimate title, top-four, and bottom-two probabilities.



\## ⚠️ Data and Methodology Notes



\- Historical goal-event records are not complete for every match.

\- Final match scores are used as the source of truth for match-result analytics.

\- The prediction model is evaluated on a time-ordered test set.

\- Monte Carlo simulation probabilities are model-based estimates, not guarantees.



\## 👩‍💻 Author



\*\*Ritika Shetye\*\*



GitHub: \[ritikashetye189](https://github.com/ritikashetye189)



\---



⭐ If you find this project interesting, feel free to explore the repository and live dashboard!

