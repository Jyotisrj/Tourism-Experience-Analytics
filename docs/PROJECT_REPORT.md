# Tourism Experience Analytics – Project Report

## 1. Introduction

The Tourism Experience Analytics project analyses historical tourism transaction data to understand visitor preferences, attraction popularity, ratings, and travel behaviour.

The project combines exploratory data analysis, data preprocessing, machine learning, recommendation techniques, and SQL analysis. An interactive Streamlit application was developed to present analytical findings and demonstrate the prediction and recommendation features.

## 2. Dataset Description

The project uses multiple datasets containing transaction, user, attraction, location, visit-mode, and attraction-type information.

The consolidated dataset contains:

| Dataset Information | Value |
|---|---:|
| Transactions | 52,930 |
| Unique users | 33,530 |
| Attractions | 30 |
| Visit years | 2013–2022 |
| Rating scale | 1–5 |
| Visit modes | 5 |

The data was inspected, cleaned, integrated, and prepared for analysis and modelling.

## 3. Approach and Methodology

The project followed these stages:

1. **Data Understanding:** Examined dataset structures, columns, data types, missing values, duplicates, and distributions.
2. **Data Cleaning:** Handled placeholder values, checked missing records, and integrated relevant datasets.
3. **Exploratory Data Analysis:** Studied ratings, visit modes, attraction popularity, attraction types, time patterns, and visitor-origin geography.
4. **Feature Engineering:** Prepared numerical and categorical features using encoding and scaling techniques.
5. **Regression:** Trained a Random Forest Regressor to estimate attraction ratings.
6. **Classification:** Trained a Random Forest Classifier to estimate visitor visit modes.
7. **Recommendation System:** Used item-based collaborative filtering with cosine similarity to recommend similar attractions.
8. **SQL Analysis:** Created a SQL Server database and executed analytical queries.
9. **Deployment:** Developed a five-page Streamlit application and deployed it online.

## 4. Exploratory Data Analysis and Visualization Insights

### 4.1 Rating Distribution

**Visualization:** Rating distribution chart.

The analysis showed that the most common ratings were 4 and 5.

- Average rating: approximately 4.16 out of 5.
- Approximately 79.16% of ratings were 4 or 5.

**Interpretation:** Recorded visitor feedback is generally positive. However, this does not necessarily mean that every attraction or visitor segment has the same experience.

**Actionable insight:** Tourism businesses can investigate lower-rated experiences to identify areas where service quality or visitor satisfaction may be improved.

### 4.2 Visit Mode Distribution

**Visualization:** Visit mode count and percentage chart.

The distribution showed:

| Visit Mode | Transactions |
|---|---:|
| Couples | 21,620 |
| Family | 15,217 |
| Friends | 10,945 |
| Solo | 4,525 |
| Business | 623 |

Couples represented approximately 40.85% of all transactions, making them the largest group.

**Interpretation:** Couples and families account for a substantial share of recorded tourism activity.

**Actionable insight:** Tourism operators could explore packages and experiences suited to couples and families while continuing to develop services for solo and business visitors.

### 4.3 Most Visited Attractions

**Visualization:** Top 10 attractions by number of visits.

The most visited attractions included:

| Attraction | Visits |
|---|---:|
| Sacred Monkey Forest Sanctuary | 13,198 |
| Waterbom Bali | 6,429 |
| Tegalalang Rice Terrace | 5,815 |
| Uluwatu Temple | 3,359 |
| Tanah Lot Temple | 3,352 |

**Interpretation:** Sacred Monkey Forest Sanctuary received substantially more recorded visits than the other attractions in the dataset.

**Actionable insight:** Popular attractions may benefit from visitor-flow planning, capacity management, and suitable visitor facilities. Less-visited attractions could be explored for potential promotion, subject to their location and available facilities.

### 4.4 Average Ratings by Visit Mode

**Visualization:** Average attraction rating by visit mode.

| Visit Mode | Average Rating |
|---|---:|
| Business | 4.31 |
| Family | 4.22 |
| Friends | 4.17 |
| Couples | 4.12 |
| Solo | 4.09 |

**Interpretation:** Business visitors recorded the highest average rating, while solo visitors recorded the lowest among the five groups. The differences are relatively small.

**Actionable insight:** Tourism businesses could compare visitor feedback across segments to understand whether different groups have different expectations or service requirements.

### 4.5 Yearly and Monthly Trends

**Visualizations:** Yearly transaction trend and monthly transaction distribution charts.

The analysis examined how recorded visits were distributed across years and months.

The dataset covers 2013–2022. The later years, particularly 2020–2022, contain comparatively limited observations, so changes during those years should be interpreted cautiously.

**Interpretation:** Time-based visualizations help identify periods with more or fewer recorded transactions. They describe the available dataset and should not automatically be interpreted as complete tourism-industry trends.

**Actionable insight:** Businesses could use reliable seasonal patterns from sufficiently represented periods when planning staffing, promotions, and visitor services.

### 4.6 Attraction Type Analysis

**Visualization:** Attraction type distribution and rating analysis.

Attraction categories were examined to compare their recorded popularity and visitor ratings.

**Interpretation:** Categorizing attractions helps identify which types receive more visits and how visitors rate different experiences.

**Actionable insight:** Tourism planners could use attraction-category comparisons to identify opportunities for improving less popular experiences and promoting categories that receive positive feedback.

### 4.7 Visitor-Origin Geography

**Visualization:** Top visitor-origin regions chart.

The geographical analysis used City, Country, Region, and Continent information from the User dataset.

**Important data limitation:** These geographical fields represent the recorded visitor home or origin information. They do not identify the destination location of the attraction.

**Interpretation:** The chart helps describe the geographical distribution of visitors in the available user records.

**Actionable insight:** Tourism businesses could use reliable visitor-origin information to explore potential audience segments and marketing regions.

## 5. Machine Learning Results

### 5.1 Rating Prediction – Random Forest Regression

A Random Forest Regressor was trained to estimate attraction ratings using tourism-related features.

| Evaluation Metric | Result |
|---|---:|
| MAE | 0.7124 |
| RMSE | 0.9085 |
| R² | 0.1241 |

**Interpretation:** The model has limited explanatory power. The evaluation results indicate that rating prediction remains a challenging task with the available features.

**Limitation:** Predicted ratings should be treated as estimates rather than exact future visitor ratings.

### 5.2 Visit Mode Prediction – Random Forest Classification

A Random Forest Classifier was trained to estimate the likely visitor mode.

The rating feature was excluded because it would only be known after the visitor's experience.

| Evaluation Metric | Result |
|---|---:|
| Accuracy | 41.99% |
| Macro F1-score | 0.3453 |
| Weighted F1-score | 0.4274 |
| Dummy baseline accuracy | 40.85% |

**Interpretation:** The classifier performs modestly above the majority-class accuracy baseline. The results show that predicting visit mode accurately is difficult with the current feature set.

**Limitation:** The predicted visit mode is indicative and should not be treated as a definitive classification.

## 6. Recommendation System

An item-based collaborative filtering approach was implemented using cosine similarity.

The user-attraction rating matrix contains:

- 33,530 users.
- 30 attractions.
- 4.5% rating density.
- 95.5% rating sparsity.

**Interpretation:** The matrix is highly sparse because most users have not rated most attractions. The system uses similarities between attraction rating patterns to generate recommendations.

The project also includes a profile-based recommendation feature in the Streamlit application. It uses historical ratings and visit frequency for matching visitor segments.

**Limitation:** Recommendations are influenced by the availability of historical ratings and may be less reliable for attractions or visitor segments with limited data.

## 7. SQL Analysis

A SQL Server database named `Tourism_Experience_Analytics` was created with the table `dbo.Tourism_Transactions`.

SQL queries were used to examine:

- Total transactions and unique users.
- Attraction popularity.
- Average attraction ratings.
- Visit-mode distribution.
- Rating distribution.
- Attraction-type performance.
- Yearly and monthly activity.
- Visitor-origin geography.
- Data quality.

The SQL analysis provides an additional way to validate and explore the findings obtained through Python.

## 8. Actionable Business Insights

Based on the analysis, the following opportunities can be explored:

1. **Visitor segmentation:** Develop experiences and packages for couples and families, who account for a large share of recorded transactions.
2. **Attraction management:** Monitor highly visited attractions to support visitor-flow planning and facility management.
3. **Experience improvement:** Examine lower ratings and visitor feedback to identify potential service improvements.
4. **Marketing opportunities:** Use visitor-origin information to explore relevant audience segments, while recognizing that it does not represent attraction destinations.
5. **Recommendation personalization:** Use visitor preferences and historical attraction ratings to provide more relevant suggestions.
6. **Further data collection:** Collect more ratings and additional attraction information to improve recommendation coverage and model development.

These are opportunities suggested by the available data, not proven causal effects.

## 9. Limitations and Future Improvements

### Limitations

- The regression model has limited explanatory power.
- Classification performance is modest.
- The collaborative filtering matrix is highly sparse.
- Only 30 attractions are represented in the transaction records.
- Later years have comparatively limited observations.
- Visitor-origin geography does not represent attraction destination geography.

### Future Improvements

- Experiment with additional features and alternative machine learning algorithms.
- Investigate class balancing and classification improvements.
- Collect more attraction ratings to reduce recommendation sparsity.
- Add richer attraction and destination information.
- Improve personalization using additional visitor feedback.
- Expand the dashboard with further analytical views.

## 10. Conclusion

The Tourism Experience Analytics project demonstrates an end-to-end analytical workflow, from data understanding and cleaning to exploratory analysis, machine learning, recommendation systems, SQL analysis, and application deployment.

The analysis identifies important patterns in visitor ratings, visit modes, and attraction popularity. The machine learning models and recommendation system demonstrate practical applications of predictive and recommendation techniques, while their limitations highlight opportunities for further improvement.

The deployed Streamlit application makes the results accessible through interactive dashboards, prediction features, and attraction recommendations.

**Live Application:** https://jyotisrj-tourism-experience-analytics-app-2yjfkj.streamlit.app/

**GitHub Repository:** https://github.com/Jyotisrj/Tourism-Experience-Analytics