
import streamlit as st
import pandas as pd
import numpy as np
import joblib

# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Tourism Experience Analytics",
    page_icon="🌍",
    layout="wide"
)


# ==================================================
# 2. LOAD DATASET
# ==================================================

@st.cache_data
def load_data():
    return pd.read_csv(
        "data/processed/tourism_cleaned.csv"
    )


tourism_data = load_data()


# ==================================================
# 3. LOAD MACHINE LEARNING MODELS
# ==================================================

@st.cache_resource
def load_regression_model():

    model = joblib.load(
        "models/random_forest_regressor.pkl"
    )

    preprocessor = joblib.load(
        "models/regression_preprocessor.pkl"
    )

    city_map = joblib.load(
        "models/regression_city_frequency_map.pkl"
    )

    return model, preprocessor, city_map


@st.cache_resource
def load_classification_model():

    model = joblib.load(
        "models/random_forest_classifier.pkl"
    )

    preprocessor = joblib.load(
        "models/classification_preprocessor.pkl"
    )

    city_map = joblib.load(
        "models/classification_city_frequency_map.pkl"
    )

    return model, preprocessor, city_map


@st.cache_resource
def load_recommendation_models():

    similarity = joblib.load(
        "models/attraction_similarity.pkl"
    )

    user_matrix = joblib.load(
        "models/user_attraction_matrix.pkl"
    )

    return similarity, user_matrix


(
    regression_model,
    regression_preprocessor,
    regression_city_frequency_map
) = load_regression_model()


(
    classification_model,
    classification_preprocessor,
    classification_city_frequency_map
) = load_classification_model()


(
    attraction_similarity_df,
    user_attraction_matrix
) = load_recommendation_models()


# ==================================================
# 4. HELPER FUNCTIONS
# ==================================================

def predict_rating(
    visit_year,
    visit_month,
    visit_mode,
    attraction,
    attraction_type,
    city,
    country,
    region,
    continent
):

    input_data = pd.DataFrame([{
        "VisitYear": visit_year,
        "VisitMonth": visit_month,
        "VisitModeName": visit_mode,
        "Attraction": attraction,
        "AttractionType": attraction_type,
        "CityName": city,
        "Country": country,
        "Region": region,
        "Continent": continent
    }])

    input_data["City_Frequency"] = (
        input_data["CityName"]
        .map(regression_city_frequency_map)
        .fillna(0)
    )

    processed_input = regression_preprocessor.transform(
        input_data
    )

    prediction = regression_model.predict(
        processed_input
    )[0]

    return max(1, min(5, prediction))


def predict_visit_mode(
    visit_year,
    visit_month,
    attraction,
    attraction_type,
    city,
    country,
    region,
    continent
):

    input_data = pd.DataFrame([{
        "VisitYear": visit_year,
        "VisitMonth": visit_month,
        "Attraction": attraction,
        "AttractionType": attraction_type,
        "CityName": city,
        "Country": country,
        "Region": region,
        "Continent": continent
    }])

    input_data["City_Frequency"] = (
        input_data["CityName"]
        .map(classification_city_frequency_map)
        .fillna(0)
    )

    processed_input = classification_preprocessor.transform(
        input_data
    )

    prediction = classification_model.predict(
        processed_input
    )[0]

    return prediction


def get_profile_recommendations(
    city,
    country,
    region,
    continent,
    preferred_mode,
    top_n=5
):

    # Start with the preferred visitor mode
    filtered_data = tourism_data[
        tourism_data["VisitModeName"] == preferred_mode
    ].copy()

    # Apply visitor location filters
    filtered_data = filtered_data[
        (filtered_data["CityName"] == city) &
        (filtered_data["Country"] == country) &
        (filtered_data["Region"] == region) &
        (filtered_data["Continent"] == continent)
    ]

    recommendation_basis = (
        "Matching visitor location and preferred visit mode"
    )

    # If no exact location matches, use preferred mode
    if filtered_data.empty:

        filtered_data = tourism_data[
            tourism_data["VisitModeName"] == preferred_mode
        ].copy()

        recommendation_basis = (
            "Historical visitors with the same preferred visit mode "
            "(no exact location match was available)"
        )

    # If still empty, use the full historical dataset
    if filtered_data.empty:

        filtered_data = tourism_data.copy()

        recommendation_basis = (
            "Overall historical attraction popularity"
        )

    recommendations = (
        filtered_data.groupby(
            ["Attraction", "AttractionType"]
        )
        .agg(
            Total_Visits=("TransactionId", "count"),
            Average_Rating=("Rating", "mean")
        )
        .reset_index()
    )

    recommendations = recommendations.sort_values(
        by=["Average_Rating", "Total_Visits"],
        ascending=[False, False]
    )

    recommendations = recommendations.head(top_n)

    return recommendations, recommendation_basis


# ==================================================
# 5. SIDEBAR NAVIGATION
# ==================================================

st.sidebar.title("🌍 Tourism Analytics")

st.sidebar.write(
    "Explore the application"
)

page = st.sidebar.radio(
    "Select a Page",
    [
        "Dashboard",
        "Tourist Profile",
        "Rating Prediction",
        "Visit Mode Prediction",
        "Attraction Recommendations"
    ]
)

st.sidebar.divider()

st.sidebar.caption(
    "Tourism Experience Analytics"
)


# ==================================================
# 6. DASHBOARD PAGE
# ==================================================

if page == "Dashboard":

    st.title("🌍 Tourism Experience Analytics")

    st.subheader(
        "Classification, Prediction, and Recommendation System"
    )

    st.write(
        "Explore tourism transactions, visitor preferences, "
        "attraction popularity and visitor ratings."
    )

    st.divider()

    # Dashboard filters

    st.sidebar.header("Dashboard Filters")

    available_years = sorted(
        tourism_data["VisitYear"].dropna().unique().tolist()
    )

    available_modes = sorted(
        tourism_data["VisitModeName"].dropna().unique().tolist()
    )

    selected_years = st.sidebar.multiselect(
        "Select Visit Year",
        options=available_years,
        default=available_years
    )

    selected_modes = st.sidebar.multiselect(
        "Select Visitor Mode",
        options=available_modes,
        default=available_modes
    )

    filtered_data = tourism_data[
        (tourism_data["VisitYear"].isin(selected_years)) &
        (tourism_data["VisitModeName"].isin(selected_modes))
    ].copy()

    # KPIs

    st.header("📊 Tourism Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric(
            "Total Transactions",
            f"{len(filtered_data):,}"
        )

    with col2:

        st.metric(
            "Unique Visitors",
            f"{filtered_data['UserId'].nunique():,}"
        )

    with col3:

        st.metric(
            "Total Attractions",
            f"{filtered_data['AttractionId'].nunique():,}"
        )

    with col4:

        average_rating = filtered_data["Rating"].mean()

        st.metric(
            "Average Rating",
            f"{average_rating:.2f} / 5"
            if pd.notna(average_rating)
            else "N/A"
        )

    st.divider()

    # Dataset preview

    st.subheader("📋 Dataset Preview")

    st.write(
        f"Showing {len(filtered_data):,} records."
    )

    if not filtered_data.empty:

        st.dataframe(
            filtered_data.head(10),
            use_container_width=True
        )

        st.divider()

        st.header("📈 Tourism Data Analysis")

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("Visitor Mode Distribution")

            mode_counts = (
                filtered_data["VisitModeName"]
                .value_counts()
            )

            st.bar_chart(mode_counts)

        with col2:

            st.subheader("Rating Distribution")

            rating_counts = (
                filtered_data["Rating"]
                .value_counts()
                .sort_index()
            )

            st.bar_chart(rating_counts)

        st.divider()

        # Popular attractions

        st.subheader("🏆 Top 10 Most Visited Attractions")

        top_attractions = (
            filtered_data.groupby("Attraction")["TransactionId"]
            .count()
            .sort_values(ascending=False)
            .head(10)
            .sort_values()
        )

        st.bar_chart(top_attractions)

        st.divider()

        # Visitor regions

        st.subheader("🌍 Top 10 Visitor Regions")

        top_regions = (
            filtered_data[
                filtered_data["Region"] != "Unknown"
            ]["Region"]
            .value_counts()
            .head(10)
            .sort_values()
        )

        if not top_regions.empty:

            st.bar_chart(top_regions)

        else:

            st.info(
                "No visitor region data available for these filters."
            )

        st.caption(
            "Geographical statistics represent recorded visitor-origin "
            "locations, not necessarily attraction destinations."
        )

    else:

        st.info(
            "No records found. Please change your dashboard filters."
        )

    st.divider()

    st.caption(
        "Dashboard developed using Python, Pandas and Streamlit."
    )


# ==================================================
# 7. TOURIST PROFILE PAGE
# ==================================================

elif page == "Tourist Profile":

    st.title("🌍 Personalized Tourist Profile")

    st.write(
        "Enter your location and travel preferences to discover "
        "attractions and predicted visitor behaviour."
    )

    st.divider()

    st.header("1. Visitor Location")

    col1, col2 = st.columns(2)

    with col1:

        city = st.selectbox(
            "Select Your City",
            sorted(
                tourism_data["CityName"]
                .dropna()
                .unique()
            ),
            key="profile_city"
        )

        country = st.selectbox(
            "Select Your Country",
            sorted(
                tourism_data["Country"]
                .dropna()
                .unique()
            ),
            key="profile_country"
        )

    with col2:

        region = st.selectbox(
            "Select Your Region",
            sorted(
                tourism_data["Region"]
                .dropna()
                .unique()
            ),
            key="profile_region"
        )

        continent = st.selectbox(
            "Select Your Continent",
            sorted(
                tourism_data["Continent"]
                .dropna()
                .unique()
            ),
            key="profile_continent"
        )

    st.divider()

    st.header("2. Travel Preferences")

    col1, col2 = st.columns(2)

    with col1:

        preferred_mode = st.selectbox(
            "Preferred Visit Mode",
            [
                "Couples",
                "Family",
                "Friends",
                "Solo",
                "Business"
            ],
            key="profile_mode"
        )

        visit_year = st.selectbox(
            "Expected Visit Year",
            sorted(
                tourism_data["VisitYear"]
                .dropna()
                .unique()
            ),
            index=len(
                sorted(
                    tourism_data["VisitYear"]
                    .dropna()
                    .unique()
                )
            ) - 1,
            key="profile_year"
        )

    with col2:

        visit_month = st.selectbox(
            "Expected Visit Month",
            list(range(1, 13)),
            key="profile_month"
        )

        attraction = st.selectbox(
            "Attraction of Interest",
            sorted(
                tourism_data["Attraction"]
                .dropna()
                .unique()
            ),
            key="profile_attraction"
        )

    attraction_type = tourism_data.loc[
        tourism_data["Attraction"] == attraction,
        "AttractionType"
    ].iloc[0]

    st.info(
        f"Selected attraction type: {attraction_type}"
    )

    st.divider()

    if st.button(
        "Generate My Travel Profile",
        type="primary",
        use_container_width=True
    ):

        # Predict visit mode

        try:

            predicted_mode = predict_visit_mode(
                visit_year,
                visit_month,
                attraction,
                attraction_type,
                city,
                country,
                region,
                continent
            )

            st.header("3. Predicted Visitor Category")

            st.success(
                f"Your predicted visitor category is: {predicted_mode}"
            )

            st.caption(
                "This prediction is based on historical data and "
                "does not guarantee your actual travel behaviour."
            )

        except Exception as e:

            st.error(
                f"Visit mode prediction failed: {e}"
            )

            predicted_mode = None

        # Generate recommendations

        st.divider()

        st.header("4. Recommended Attractions")

        try:

            recommendations, recommendation_basis = (
                get_profile_recommendations(
                    city,
                    country,
                    region,
                    continent,
                    preferred_mode,
                    top_n=5
                )
            )

            st.caption(
                f"Recommendation basis: {recommendation_basis}"
            )

            if recommendations.empty:

                st.warning(
                    "No attraction recommendations are available."
                )

            else:

                # Predict rating for each recommended attraction

                predicted_ratings = []

                for _, row in recommendations.iterrows():

                    rating = predict_rating(
                        visit_year,
                        visit_month,
                        preferred_mode,
                        row["Attraction"],
                        row["AttractionType"],
                        city,
                        country,
                        region,
                        continent
                    )

                    predicted_ratings.append(rating)

                recommendations = recommendations.copy()

                recommendations["Predicted_Rating"] = (
                    predicted_ratings
                )

                recommendations["Average_Rating"] = (
                    recommendations["Average_Rating"].round(2)
                )

                recommendations["Predicted_Rating"] = (
                    recommendations["Predicted_Rating"].round(2)
                )

                recommendations = recommendations.rename(
                    columns={
                        "Attraction": "Recommended Attraction",
                        "AttractionType": "Attraction Type",
                        "Total_Visits": "Historical Visits",
                        "Average_Rating": "Historical Average Rating",
                        "Predicted_Rating": "Predicted Rating"
                    }
                )

                st.dataframe(
                    recommendations,
                    use_container_width=True,
                    hide_index=True
                )

                st.success(
                    "Your personalized attraction recommendations "
                    "are ready!"
                )

        except Exception as e:

            st.error(
                f"Recommendation generation failed: {e}"
            )

    st.divider()

    st.caption(
        "Recommendations are based on historical attraction ratings "
        "and visitor segments. Predicted ratings are model estimates."
    )


# ==================================================
# 8. RATING PREDICTION PAGE
# ==================================================

elif page == "Rating Prediction":

    st.title("⭐ Attraction Rating Prediction")

    st.write(
        "Predict the expected attraction rating using "
        "the trained Random Forest Regression model."
    )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        visit_year = st.selectbox(
            "Visit Year",
            sorted(tourism_data["VisitYear"].dropna().unique()),
            key="rating_year"
        )

        visit_month = st.selectbox(
            "Visit Month",
            list(range(1, 13)),
            key="rating_month"
        )

        visit_mode = st.selectbox(
            "Visitor Mode",
            sorted(tourism_data["VisitModeName"].dropna().unique()),
            key="rating_mode"
        )

        attraction = st.selectbox(
            "Attraction",
            sorted(tourism_data["Attraction"].dropna().unique()),
            key="rating_attraction"
        )

        attraction_type = st.selectbox(
            "Attraction Type",
            sorted(tourism_data["AttractionType"].dropna().unique()),
            key="rating_type"
        )

    with col2:

        city = st.selectbox(
            "Visitor City",
            sorted(tourism_data["CityName"].dropna().unique()),
            key="rating_city"
        )

        country = st.selectbox(
            "Visitor Country",
            sorted(tourism_data["Country"].dropna().unique()),
            key="rating_country"
        )

        region = st.selectbox(
            "Visitor Region",
            sorted(tourism_data["Region"].dropna().unique()),
            key="rating_region"
        )

        continent = st.selectbox(
            "Visitor Continent",
            sorted(tourism_data["Continent"].dropna().unique()),
            key="rating_continent"
        )

    st.divider()

    if st.button(
        "Predict Attraction Rating",
        type="primary"
    ):

        try:

            prediction = predict_rating(
                visit_year,
                visit_month,
                visit_mode,
                attraction,
                attraction_type,
                city,
                country,
                region,
                continent
            )

            st.success(
                "Rating prediction completed!"
            )

            st.metric(
                "Predicted Attraction Rating",
                f"{prediction:.2f} / 5"
            )

            st.caption(
                "This is a model-based estimate, not a guaranteed rating."
            )

        except Exception as e:

            st.error(
                f"Rating prediction failed: {e}"
            )


# ==================================================
# 9. VISIT MODE PREDICTION PAGE
# ==================================================

elif page == "Visit Mode Prediction":

    st.title("👥 Visit Mode Prediction")

    st.write(
        "Predict the likely visitor category using "
        "the Random Forest Classification model."
    )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        visit_year = st.selectbox(
            "Visit Year",
            sorted(tourism_data["VisitYear"].dropna().unique()),
            key="class_year"
        )

        visit_month = st.selectbox(
            "Visit Month",
            list(range(1, 13)),
            key="class_month"
        )

        attraction = st.selectbox(
            "Attraction",
            sorted(tourism_data["Attraction"].dropna().unique()),
            key="class_attraction"
        )

        attraction_type = st.selectbox(
            "Attraction Type",
            sorted(tourism_data["AttractionType"].dropna().unique()),
            key="class_type"
        )

    with col2:

        city = st.selectbox(
            "Visitor City",
            sorted(tourism_data["CityName"].dropna().unique()),
            key="class_city"
        )

        country = st.selectbox(
            "Visitor Country",
            sorted(tourism_data["Country"].dropna().unique()),
            key="class_country"
        )

        region = st.selectbox(
            "Visitor Region",
            sorted(tourism_data["Region"].dropna().unique()),
            key="class_region"
        )

        continent = st.selectbox(
            "Visitor Continent",
            sorted(tourism_data["Continent"].dropna().unique()),
            key="class_continent"
        )

    st.divider()

    if st.button(
        "Predict Visit Mode",
        type="primary"
    ):

        try:

            prediction = predict_visit_mode(
                visit_year,
                visit_month,
                attraction,
                attraction_type,
                city,
                country,
                region,
                continent
            )

            st.success(
                "Visit mode prediction completed!"
            )

            st.metric(
                "Predicted Visitor Category",
                prediction
            )

            st.caption(
                "This is a model prediction, not a guaranteed visitor category."
            )

        except Exception as e:

            st.error(
                f"Visit mode prediction failed: {e}"
            )


# ==================================================
# 10. ATTRACTION RECOMMENDATION PAGE
# ==================================================

elif page == "Attraction Recommendations":

    st.title("🎯 Personalized Attraction Recommendations")

    st.write(
        "Discover attractions based on a user's "
        "historical attraction ratings."
    )

    st.divider()

    user_id = st.number_input(
        "Enter User ID",
        min_value=1,
        step=1,
        value=14
    )

    top_n = st.selectbox(
        "Number of Recommendations",
        [3, 5, 10],
        index=1
    )

    if st.button(
        "Get Recommendations",
        type="primary"
    ):

        if user_id not in user_attraction_matrix.index:

            st.warning(
                "User ID not found in the recommendation dataset."
            )

        else:

            user_ratings = (
                user_attraction_matrix
                .loc[user_id]
                .dropna()
            )

            if user_ratings.empty:

                st.warning(
                    "No rating history available for this user."
                )

            else:

                recommendation_scores = (
                    attraction_similarity_df[user_ratings.index]
                    .mul(user_ratings, axis=1)
                    .sum(axis=1)
                )

                similarity_totals = (
                    attraction_similarity_df[user_ratings.index]
                    .sum(axis=1)
                )

                recommendation_scores = (
                    recommendation_scores /
                    similarity_totals.replace(0, np.nan)
                )

                recommendation_scores = (
                    recommendation_scores
                    .drop(user_ratings.index)
                    .dropna()
                    .sort_values(ascending=False)
                    .head(top_n)
                )

                recommendations = (
                    recommendation_scores
                    .rename_axis("Recommended Attraction")
                    .reset_index(name="Recommendation Score")
                )

                if recommendations.empty:

                    st.info(
                        "No recommendations available for this user."
                    )

                else:

                    recommendations["Recommendation Score"] = (
                        recommendations["Recommendation Score"].round(2)
                    )

                    st.success(
                        "Personalized recommendations generated successfully!"
                    )

                    st.subheader("Recommended Attractions")

                    st.dataframe(
                        recommendations,
                        use_container_width=True,
                        hide_index=True
                    )

    st.divider()

    st.caption(
        "Recommendations are based on historical user-rating similarities."
    )
