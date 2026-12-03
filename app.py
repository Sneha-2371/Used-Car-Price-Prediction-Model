import joblib
import streamlit as st
import pandas as pd


# =========================================================
# 1. LOAD DATA, MODEL AND TRAINING COLUMNS
# =========================================================

df = pd.read_csv("car_prediction/data/car prediction.csv")

model = joblib.load(
    "car_prediction/notebook/car_price_model.pkl"
)

training_columns = joblib.load(
    "car_prediction/notebook/training_columns.pkl"
)


# =========================================================
# 2. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Car Price Prediction",
    page_icon="🚗",
    layout="wide"
)


# =========================================================
# 3. TITLE
# =========================================================

st.title("Car Price Prediction System 🚗")

st.write(
    "Predict the estimated selling price of a used car using Machine Learning."
)


# =========================================================
# 4. CLEAN DATA
# =========================================================

# Convert categorical columns to string
# This prevents float/string sorting errors.

categorical_columns = [
    "Brand",
    "Model",
    "Fuel Type",
    "Transmission",
    "Condition"
]

for column in categorical_columns:
    if column in df.columns:
        df[column] = df[column].fillna("Unknown").astype(str)


# =========================================================
# 5. CREATE DROPDOWN VALUES
# =========================================================

brands = sorted(df["Brand"].unique().tolist())

models = sorted(df["Model"].unique().tolist())

fuel_types = sorted(
    df["Fuel Type"].unique().tolist()
)

transmissions = sorted(
    df["Transmission"].unique().tolist()
)

conditions = sorted(
    df["Condition"].unique().tolist()
)


# =========================================================
# 6. USER INPUT
# =========================================================

col1, col2 = st.columns(2)


# ---------------------------------------------------------
# LEFT COLUMN
# ---------------------------------------------------------

with col1:

    st.subheader("Enter Car Details")

    brand = st.selectbox(
        "Brand",
        brands
    )

    model_name = st.selectbox(
        "Model",
        models
    )

    year = st.number_input(
        "Year",
        min_value=1990,
        max_value=2026,
        value=2020,
        step=1
    )

    engine = st.number_input(
        "Engine Size",
        min_value=0.5,
        max_value=10.0,
        value=2.0,
        step=0.1
    )

    fuel = st.selectbox(
        "Fuel Type",
        fuel_types
    )

    transmission = st.selectbox(
        "Transmission",
        transmissions
    )

    mileage = st.number_input(
        "Mileage",
        min_value=0,
        max_value=1000000,
        value=50000,
        step=1000
    )

    condition = st.selectbox(
        "Condition",
        conditions
    )


# =========================================================
# 7. PREDICTION SECTION
# =========================================================

with col2:

    st.subheader("Prediction")

    st.info(
        "Fill all details and click the Predict Price button."
    )

    predict_button = st.button(
        "🚗 Predict Price",
        use_container_width=True
    )

    if predict_button:

        # -------------------------------------------------
        # CREATE INPUT DATAFRAME
        # -------------------------------------------------

        input_data = pd.DataFrame({
            "Brand": [brand],
            "Model": [model_name],
            "Year": [year],
            "Engine Size": [engine],
            "Fuel Type": [fuel],
            "Transmission": [transmission],
            "Mileage": [mileage],
            "Condition": [condition]
        })


        # -------------------------------------------------
        # ONE-HOT ENCODING
        # -------------------------------------------------

        input_encoded = pd.get_dummies(
            input_data,
            columns=[
                "Brand",
                "Model",
                "Fuel Type",
                "Transmission",
                "Condition"
            ]
        )


        # -------------------------------------------------
        # CONVERT TRAINING COLUMNS TO LIST
        # -------------------------------------------------

        training_columns_list = list(training_columns)


        # -------------------------------------------------
        # ALIGN INPUT WITH TRAINING COLUMNS
        # -------------------------------------------------

        input_encoded = input_encoded.reindex(
            columns=training_columns_list,
            fill_value=0
        )


        # -------------------------------------------------
        # MAKE PREDICTION
        # -------------------------------------------------

        prediction = model.predict(input_encoded)


        predicted_price = prediction[0]


        # -------------------------------------------------
        # DISPLAY RESULT
        # -------------------------------------------------

        st.success("Prediction completed successfully! 🎉")

        st.metric(
            label="Estimated Car Price",
            value=f"₹ {predicted_price:,.2f}"
        )


        st.write(
            f"### 💰 Estimated Selling Price: ₹ {predicted_price:,.2f}"
        )