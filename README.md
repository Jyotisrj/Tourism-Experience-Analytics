# Tourism Experience Analytics: Classification, Prediction & Recommendation System

An end-to-end data analytics and machine learning project that explores tourism experiences, analyses visitor ratings and travel preferences, predicts tourist behaviour, and recommends attractions using historical tourism data.

**Live Application:** [Tourism Experience Analytics](https://jyotisrj-tourism-experience-analytics-app-2yjfkj.streamlit.app/)

**GitHub Repository:** [Tourism-Experience-Analytics](https://github.com/Jyotisrj/Tourism-Experience-Analytics)

---

## Project Overview

This project analyses tourism transaction data to understand visitor preferences, attraction popularity, and travel behaviour. It combines data cleaning, exploratory data analysis, feature engineering, machine learning, recommendation techniques, SQL analysis, and an interactive Streamlit application.

The project includes three analytical and machine learning components:

- **Rating Prediction:** Estimates attraction ratings using a Random Forest Regressor.
- **Visit Mode Prediction:** Predicts a likely visit mode using a Random Forest Classifier.
- **Attraction Recommendation:** Recommends similar attractions using item-based collaborative filtering.

A profile-based recommendation feature is also available in the Streamlit application. It uses historical ratings and visit frequency for similar visitor segments.

## Project Objectives

- Explore tourism transaction data and identify meaningful patterns.
- Understand visitor ratings, travel preferences, and attraction popularity.
- Perform data cleaning, integration, and feature engineering.
- Build machine learning models for rating and visit-mode prediction.
- Develop an attraction recommendation system.
- Perform SQL-based analysis to answer business questions.
- Build and deploy an interactive application using Streamlit.

## Dataset Overview

The cleaned dataset contains:

| Description | Value |
|---|---:|
| Total transactions | 52,930 |
| Unique users | 33,530 |
| Attractions | 30 |
| Visit years | 2013–2022 |
| Rating scale | 1–5 |
| Visit modes | 5 |

The project uses multiple source datasets, including transaction, user, city, country, region, continent, visit mode, attraction type, and attraction information.

The final cleaned dataset is stored at:

`data/processed/tourism_cleaned.csv`

## Technologies Used

- **Programming:** Python
- **Data Analysis:** Pandas, NumPy
- **Data Visualization:** Matplotlib, Seaborn
- **Machine Learning:** Scikit-learn
- **Recommendation System:** SciPy, cosine similarity
- **Model Persistence:** Joblib
- **Database:** Microsoft SQL Server, T-SQL
- **Application:** Streamlit
- **Version Control:** Git, GitHub, Git LFS

## Project Workflow

1. **Data Understanding:** Inspected the source datasets, columns, data types, missing values, duplicates, and distributions.
2. **Data Cleaning and Integration:** Cleaned and combined the tourism datasets to create a consolidated dataset.
3. **Exploratory Data Analysis:** Analysed visitor ratings, visit modes, attraction popularity, attraction types, time patterns, and visitor-origin geography.
4. **Feature Engineering:** Prepared numerical and categorical features, performed encoding and scaling, and created training and testing datasets.
5. **Regression:** Built and evaluated a Random Forest Regressor to estimate attraction ratings.
6. **Classification:** Built and evaluated a Random Forest Classifier to estimate visitor visit modes.
7. **Recommendation System:** Implemented item-based collaborative filtering using cosine similarity.
8. **SQL Analysis:** Created a SQL Server database and performed business-focused queries.
9. **Deployment:** Developed and deployed an interactive Streamlit application.

## Machine Learning Models and Evaluation

### 1. Rating Prediction – Random Forest Regression

The regression model estimates a visitor's attraction rating based on selected tourism-related features.

| Metric | Result |
|---|---:|
| MAE | 0.7124 |
| RMSE | 0.9085 |
| R² Score | 0.1241 |

The model provides rating estimates, but its R² score indicates limited explanatory power. Predictions should therefore be interpreted as estimates rather than exact ratings.

### 2. Visit Mode Prediction – Random Forest Classification

The classification model estimates the likely visit mode using tourism and visitor-related features. The rating column was excluded to avoid using information that would only be available after a visit.

| Metric | Result |
|---|---:|
| Accuracy | 41.99% |
| Macro F1-score | 0.3453 |
| Weighted F1-score | 0.4274 |
| Dummy baseline accuracy | 40.85% |

The model performs only modestly above the majority-class accuracy baseline. Its predictions are indicative and should not be treated as definitive visitor behaviour.

### 3. Attraction Recommendation – Item-Based Collaborative Filtering

The recommendation system uses historical user-attraction ratings and cosine similarity to identify attractions with similar rating patterns.

- User-attraction matrix: 33,530 users × 30 attractions.
- Similarity matrix: 30 × 30.
- Rating matrix density: 4.5%.
- Rating matrix sparsity: 95.5%.

The dataset is sparse, so recommendations are limited by the availability of historical ratings. Recommendation scores are estimates based on observed rating patterns.

### Profile-Based Recommendations

The Tourist Profile page also provides recommendations based on selected visitor details, such as location, preferred visit mode, year, month, and attraction of interest.

This feature uses historical ratings and visit frequency for matching visitor segments, with fallback recommendations when a segment has limited data. It is a segment-based approach and is different from the collaborative filtering model.

## Key Findings

- The overall average attraction rating is approximately **4.16 out of 5**.
- Approximately **79.16%** of recorded ratings are 4 or 5.
- **Couples** are the largest visit-mode group, representing approximately **40.85%** of transactions.
- **Sacred Monkey Forest Sanctuary** is the most visited attraction, with **13,198 visits**.
- Average ratings vary across visit modes, with Business visitors recording the highest average in this dataset.
- The recommendation matrix is highly sparse, which limits the amount of user-attraction rating information available for collaborative filtering.

## Streamlit Application

The deployed application contains five pages:

1. **Dashboard**
   - Displays key tourism KPIs.
   - Provides year and visit-mode filters.
   - Visualizes ratings, visit modes, popular attractions, and visitor-origin regions.

2. **Tourist Profile**
   - Accepts visitor profile and travel preference inputs.
   - Estimates a likely visit mode.
   - Provides profile-based attraction recommendations and estimated ratings.

3. **Rating Prediction**
   - Estimates an attraction rating using the trained regression model.

4. **Visit Mode Prediction**
   - Estimates a likely visit mode using the trained classification model.

5. **Attraction Recommendations**
   - Recommends similar attractions using item-based collaborative filtering.

**Open the live application:**  
https://jyotisrj-tourism-experience-analytics-app-2yjfkj.streamlit.app/

## SQL Analysis

A SQL Server database named `Tourism_Experience_Analytics` was created with the table:

`dbo.Tourism_Transactions`

The SQL analysis includes queries for:

- Transaction and unique-user summaries.
- Attraction popularity and average ratings.
- Visit-mode distribution.
- Rating distribution.
- Attraction-type analysis.
- Yearly and monthly trends.
- Visitor-origin geography.
- Data quality validation.

The SQL scripts and business insights are available in the `sql/` directory.

**Important geography note:** City, Country, Region, and Continent describe the recorded visitor home/origin information from the User dataset. They should not be interpreted as the geographical destination of the attraction.

SQL Server is used for the separate database analysis. The deployed Streamlit application loads the processed CSV and saved model files; it does not require a live SQL Server connection.

## Project Documentation

A separate project report explains:

- The project approach and analytical workflow.
- The exploratory data analysis and visualizations.
- Important trends and findings.
- Machine learning model evaluation.
- Recommendation system methodology and limitations.
- Actionable business insights.

**Report:** [`docs/PROJECT_REPORT.md`](docs/PROJECT_REPORT.md)

## Project Structure

```text
Tourism-Experience-Analytics/
│
├── .gitattributes
├── .streamlit/
│   └── config.toml
│
├── app.py
├── requirements.txt
├── README.md
│
├── data/
│   └── processed/
│       └── tourism_cleaned.csv
│
├── models/
│   ├── random_forest_regressor.pkl
│   ├── random_forest_classifier.pkl
│   ├── attraction_similarity.pkl
│   ├── user_attraction_matrix.pkl
│   ├── regression_preprocessor.pkl
│   ├── classification_preprocessor.pkl
│   ├── regression_city_frequency_map.pkl
│   └── classification_city_frequency_map.pkl
│
├── notebooks/
│   └── *.ipynb
│
├── sql/
│   ├── 01_create_database.sql
│   ├── 03_data_import_validation.sql
│   ├── 04_analysis_queries.sql
│   └── 05_sql_business_insights.md
│
└── docs/
    └── PROJECT_REPORT.md
```

## Installation and Local Setup

### 1. Install Git LFS

The repository contains large trained model files tracked using Git LFS.

Install Git LFS from [git-lfs.com](https://git-lfs.com/) and initialize it:

```bash
git lfs install
```

### 2. Clone the Repository

```bash
git clone https://github.com/Jyotisrj/Tourism-Experience-Analytics.git
```

### 3. Open the Project Folder

```bash
cd Tourism-Experience-Analytics
```

### 4. Download LFS Files

```bash
git lfs pull
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Streamlit Application

```bash
streamlit run app.py
```

The application will open in your browser.

## Limitations

- The regression model has limited explanatory power, as reflected by its R² score.
- The classification model has modest predictive performance and is only slightly above the majority-class accuracy baseline.
- The collaborative filtering recommendation system operates on a sparse rating matrix.
- The dataset contains only 30 attractions in the transaction records.
- Visitor-origin geography does not represent attraction destination geography.
- Recommendations and predictions should be interpreted as estimates based on historical data.

## Future Improvements

- Improve model performance through additional feature engineering and model experimentation.
- Explore class balancing and alternative classification algorithms.
- Investigate methods for handling sparse recommendation data.
- Add more attraction and destination information.
- Improve recommendation personalization with additional user feedback.
- Add more interactive filters and visualizations to the dashboard.

---

**Project Type:** Data Analytics | Machine Learning | Recommendation System | SQL | Streamlit

**Live Demo:** https://jyotisrj-tourism-experience-analytics-app-2yjfkj.streamlit.app/

**GitHub:** https://github.com/Jyotisrj/Tourism-Experience-Analytics
