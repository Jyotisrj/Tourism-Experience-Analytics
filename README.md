# Tourism Experience Analytics
### Classification, Prediction, and Personalized Recommendation System

## Project Overview

Tourism Experience Analytics is a data analytics and machine learning project designed to analyze tourist behavior, predict visitor preferences, estimate attraction ratings, and recommend tourist attractions based on historical visitor data.

The project combines Python, Machine Learning, SQL Server, and Streamlit to provide an interactive tourism analytics solution.
 
## Project Objectives

- Analyze tourism transactions and visitor behavior.
- Identify popular tourist attractions and visitor preferences.
- Predict attraction ratings using Regression.
- Classify visitor travel modes using Machine Learning.
- Recommend attractions using Collaborative Filtering.
- Develop an interactive Streamlit application.

## Technologies Used

- **Programming:** Python
- **Data Analysis:** Pandas, NumPy
- **Visualization:** Matplotlib, Seaborn, Streamlit
- **Machine Learning:** Scikit-learn, Random Forest
- **Recommendation System:** Cosine Similarity, Collaborative Filtering
- **Database:** Microsoft SQL Server
- **Deployment:** Streamlit Community Cloud
- **Development Tools:** VS Code, Jupyter Notebook, SSMS

## Dataset Overview

The project uses tourism transaction data containing:

- 52,930 transactions
- 33,530 unique users
- 30 tourist attractions
- Visitor ratings from 1 to 5
- Visitor modes: Business, Couples, Family, Friends, and Solo

## Machine Learning Models

### 1. Regression Model
Predicts expected attraction ratings using a Random Forest Regressor.

### 2. Classification Model
Predicts visitor travel mode using a Random Forest Classifier.

### 3. Recommendation System
Uses item-based collaborative filtering and cosine similarity to recommend attractions based on historical user ratings.

### 4. Profile-Based Recommendations
Generates attraction recommendations for new tourists using historical attraction ratings and visitor segments.

## SQL Analysis

SQL Server was used to store the cleaned tourism dataset and perform business analysis queries, including:

- Tourism transaction analysis
- Visitor mode distribution
- Attraction popularity
- Average attraction ratings
- Monthly and yearly trends
- Visitor-origin geographical analysis
- Data quality validation

## Streamlit Application

The application contains five pages:

1. **Dashboard:** Tourism KPIs and visualizations.
2. **Tourist Profile:** Personalized recommendations based on visitor details and travel preferences.
3. **Rating Prediction:** Predicts attraction ratings.
4. **Visit Mode Prediction:** Predicts visitor categories.
5. **Attraction Recommendations:** Generates recommendations for existing users using historical ratings.

## Project Structure

```text
Tourism-Experience-Analytics/
├── app.py
├── requirements.txt
├── data/
├── models/
├── notebooks/
├── sql/
└── .streamlit/
```

## How to Run the Project

1. Clone this repository.
2. Create and activate a Python virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the Streamlit application:

```bash
streamlit run app.py
```

## Project Limitations

- The regression and classification models have modest predictive performance.
- The recommendation matrix is highly sparse.
- Recommendations and predictions are estimates based on historical data.
- Visitor-origin locations should not be interpreted as attraction destinations.

## Author

Developed as a Tourism Experience Analytics project using Python, Machine Learning, SQL Server, and Streamlit.
