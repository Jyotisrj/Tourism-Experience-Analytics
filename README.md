# Tourism Experience Analytics: Classification, Prediction & Recommendation System

[![Live App](https://img.shields.io/badge/Streamlit-Live%20Demo-FF4B4B?logo=streamlit&logoColor=white)](https://jyotisrj-tourism-experience-analytics-app-2yjfkj.streamlit.app/)
[![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Scikit--learn-orange)](https://scikit-learn.org/)
[![Database](https://img.shields.io/badge/Database-SQL%20Server-red?logo=microsoftsqlserver&logoColor=white)](https://www.microsoft.com/en-us/sql-server)

## 🚀 Live Application

**Explore the deployed application here:**

[Tourism Experience Analytics – Live Streamlit App](https://jyotisrj-tourism-experience-analytics-app-2yjfkj.streamlit.app/)

## 📌 Project Overview

Tourism Experience Analytics is an end-to-end data analytics and machine learning project designed to analyze tourist experiences, predict visitor ratings, classify tourist visit modes, and recommend attractions.

The project uses historical tourism transaction data to identify travel patterns, understand visitor preferences, and generate data-driven insights.

It combines Python, Machine Learning, SQL Server, and Streamlit to build an interactive tourism analytics application.

## 🎯 Project Objectives

- Analyze historical tourism transaction data.
- Understand tourist ratings and attraction preferences.
- Identify popular attractions and visitor patterns.
- Predict tourist attraction ratings using regression.
- Classify tourist visit modes using machine learning.
- Develop an attraction recommendation system.
- Perform business analysis using SQL Server.
- Build and deploy an interactive Streamlit application.

## 🗂️ Dataset Overview

The project uses multiple tourism-related datasets containing visitor, transaction, attraction, location, and visit-mode information.

### Main Dataset Statistics

| Metric | Value |
|---|---:|
| Total Transactions | 52,930 |
| Unique Users | 33,530 |
| Unique Attractions | 30 |
| Rating Scale | 1–5 |
| Visit Modes | 5 |

### Visit Modes

- Couples
- Family
- Friends
- Solo
- Business

The final cleaned dataset contains 52,930 records and 22 columns.

## 🛠️ Technologies Used

| Category | Tools & Technologies |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn |
| Recommendation System | Cosine Similarity, Collaborative Filtering |
| Database | Microsoft SQL Server |
| SQL Analysis | SQL Queries |
| Model Storage | Joblib |
| Web Application | Streamlit |
| Development Environment | VS Code, Jupyter Notebook |
| Version Control | Git, GitHub, Git LFS |
| Deployment | Streamlit Community Cloud |

## 📊 Project Workflow

1. Data Collection and Understanding
2. Exploratory Data Analysis (EDA)
3. Data Cleaning and Preprocessing
4. Feature Engineering
5. Machine Learning Model Development
6. Recommendation System Development
7. SQL Business Analysis
8. Streamlit Application Development
9. GitHub Version Control
10. Cloud Deployment

## 🤖 Machine Learning Models

### 1. Rating Prediction – Regression

- Algorithm: Random Forest Regressor
- Objective: Predict the expected attraction rating based on visitor and attraction-related features.
- Evaluation Metrics: MAE, MSE, RMSE, and R² Score.

### 2. Visit Mode Prediction – Classification

- Algorithm: Random Forest Classifier
- Objective: Predict the likely tourist visit mode, such as Couples, Family, Friends, Solo, or Business.
- Evaluation Metrics: Accuracy, Precision, Recall, and F1-score.

### 3. Attraction Recommendation System

- Approach: Item-Based Collaborative Filtering
- Technique: Cosine Similarity
- Objective: Recommend attractions based on similarities in historical user rating patterns.

### 4. Tourist Profile-Based Recommendations

The application also provides profile-based recommendations using historical attraction ratings and visit frequencies.

Recommendations consider visitor location, preferred visit mode, and travel preferences.

## 🗄️ SQL Server Analysis

Microsoft SQL Server was used to store and analyze the cleaned tourism transaction dataset.

The SQL analysis includes:

- Total transactions and unique users.
- Average tourist ratings.
- Most popular attractions.
- Visit mode distribution.
- Attraction type analysis.
- Yearly and monthly tourism trends.
- Visitor-origin geographical analysis.
- Data quality and validation checks.

**Note:** The geographical fields represent visitor-origin locations recorded in the User dataset, not necessarily the destinations of the attractions.

## 📱 Streamlit Application Features

The deployed application contains five interactive pages:

### 1. Dashboard
- Key performance indicators.
- Visit mode distribution.
- Rating distribution.
- Top 10 attractions.
- Visitor-origin region analysis.
- Interactive filters.

### 2. Tourist Profile
- Enter visitor location and preferences.
- Select preferred visit mode.
- Select travel year and month.
- Choose an attraction of interest.
- View predicted visit mode.
- Receive profile-based attraction recommendations.

### 3. Rating Prediction
- Enter attraction and visitor-related details.
- Predict expected attraction ratings.

### 4. Visit Mode Prediction
- Enter visitor and attraction information.
- Predict the likely visit mode.

### 5. Attraction Recommendations
- Generate personalized recommendations using historical user-attraction rating patterns.
- Explore similar attractions.

## 📁 Project Structure

```text
Tourism-Experience-Analytics/
│
├── .streamlit/
│   └── config.toml
│
├── app.py
│
├── data/
│   └── processed/
│       └── tourism_cleaned.csv
│
├── models/
│   ├── random_forest_regressor.pkl
│   ├── random_forest_classifier.pkl
│   ├── regression_preprocessor.pkl
│   ├── classification_preprocessor.pkl
│   ├── regression_city_frequency_map.pkl
│   ├── classification_city_frequency_map.pkl
│   ├── attraction_similarity.pkl
│   └── user_attraction_matrix.pkl
│
├── notebooks/
│   └── Project analysis and model development notebooks
│
├── sql/
│   ├── 01_create_database.sql
│   ├── 03_data_import_validation.sql
│   ├── 04_analysis_queries.sql
│   └── 05_sql_business_insights.md
│
├── requirements.txt
└── README.md
```

## ⚙️ Run the Project Locally

### Step 1: Clone the Repository

```bash
git clone https://github.com/Jyotisrj/Tourism-Experience-Analytics.git
```

### Step 2: Navigate to the Project Folder

```bash
cd Tourism-Experience-Analytics
```

### Step 3: Create a Virtual Environment (Optional)

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run the Streamlit Application

```bash
streamlit run app.py
```

The application will open in your browser.

**Note:** The repository uses Git LFS for large machine learning model files. Make sure Git LFS is installed before cloning the repository:

```bash
git lfs install
git lfs pull
```

## 📈 Key Insights

- Couples represent the largest visit-mode segment in the dataset.
- The overall average attraction rating is approximately 4.16.
- Approximately 79% of recorded ratings are 4 or 5.
- Sacred Monkey Forest Sanctuary has the highest recorded visit frequency.
- The recommendation matrix is sparse, so recommendations should be interpreted as estimates.

## ⚠️ Model Limitations

- The regression model has modest predictive performance.
- Visit-mode classification performance is limited by overlapping visitor patterns.
- The user-attraction rating matrix has approximately 4.5% density.
- Predictions and recommendations are estimates based on historical data.
- Visitor-origin geography should not be interpreted as attraction destination geography.

## 👩‍💻 Author

**Jyoti**

M.Sc. Computer Science

GitHub: [Jyotisrj](https://github.com/Jyotisrj)

LinkedIn: [Jyoti](https://linkedin.com/in/jyotisaroj2071)

---

⭐ If you find this project interesting, feel free to explore the repository and the live application!

**Project:** Tourism Experience Analytics – Classification, Prediction, and Recommendation System.
