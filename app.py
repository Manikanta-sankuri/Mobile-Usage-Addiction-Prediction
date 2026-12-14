
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Mobile Usage Addiction Prediction",
    page_icon="📱",
    layout="wide"
)

# Load the saved machine learning model
@st.cache_resource
def load_model():
    model_path = Path(__file__).parent / "models" / "best_model.pkl"
    return joblib.load(model_path)

try:
    model = load_model()
except Exception as e:
    st.error(f"Unable to load the model: {e}")
    st.stop()

# Application title
st.title("📱 Mobile Usage Addiction Prediction")

st.write("""
This application predicts mobile usage addiction scores
based on smartphone usage, lifestyle and behavioural
patterns using Machine Learning.
""")

st.divider()

with st.form("prediction_form"):

    # Personal information
    st.subheader("👤 Personal Information")

    col1, col2 = st.columns(2)

    with col1:
        age = st.number_input("Age", 2, 100, 25)

    with col2:
        gender = st.selectbox(
            "Gender",
            ["Male", "Female", "Other"]
        )

    st.divider()

    # Mobile usage habits
    st.subheader("📱 Mobile Usage Habits")

    col1, col2, col3 = st.columns(3)

    with col1:
        daily_usage = st.slider(
            "Daily Usage Hours", 0.0, 11.5, 5.0, 0.1
        )

        phone_checks = st.slider(
            "Phone Checks Per Day", 20, 150, 70
        )

        apps_used = st.slider(
            "Apps Used Daily", 5, 20, 10
        )

    with col2:
        social_media = st.slider(
            "Time on Social Media (Hours)", 0.0, 5.0, 2.0, 0.1
        )

        gaming = st.slider(
            "Time on Gaming (Hours)", 0.0, 4.0, 1.0, 0.1
        )

        education = st.slider(
            "Time on Education (Hours)", 0.0, 3.0, 1.0, 0.1
        )

    with col3:
        screen_before_bed = st.slider(
            "Screen Time Before Bed (Hours)", 0.0, 2.6, 1.0, 0.1
        )

        weekend_usage = st.slider(
            "Weekend Usage Hours", 0.0, 14.0, 6.0, 0.1
        )

        usage_purpose = st.selectbox(
            "Primary Phone Usage Purpose",
            ["Browsing", "Education", "Social Media", "Gaming", "Other"]
        )

    st.divider()

    # Lifestyle information
    st.subheader("🏃 Lifestyle Information")

    col1, col2, col3 = st.columns(3)

    with col1:
        sleep_hours = st.slider(
            "Sleep Hours", 3.0, 10.0, 7.0, 0.1
        )

        exercise_hours = st.slider(
            "Exercise Hours", 0.0, 4.0, 1.0, 0.1
        )

    with col2:
        social_interactions = st.slider(
            "Social Interactions", 0, 10, 5
        )

        family_communication = st.slider(
            "Family Communication", 1, 10, 5
        )

    with col3:
        intellectual_performance = st.slider(
            "Intellectual Performance", 50, 100, 75
        )

    st.divider()

    # Behavioural information
    st.subheader("🧠 Behavioural Information")

    col1, col2, col3 = st.columns(3)

    with col1:
        anxiety = st.slider("Anxiety Level", 1, 10, 5)

    with col2:
        depression = st.slider("Depression Level", 1, 10, 5)

    with col3:
        self_esteem = st.slider("Self Esteem", 1, 10, 5)

    st.caption(
        "Behavioural ratings are dataset-style inputs, "
        "not clinically validated assessments."
    )

    st.divider()

    submitted = st.form_submit_button(
        "Predict Addiction Level",
        type="primary",
        use_container_width=True
    )

# Generate prediction
if submitted:

    if social_media + gaming + education > daily_usage + 0.000001:
        st.error("Activity hours cannot exceed daily usage hours.")
        st.stop()

    if screen_before_bed > daily_usage:
        st.error("Screen time before bed cannot exceed daily usage.")
        st.stop()

    input_data = pd.DataFrame({
        "Age": [age],
        "Gender": [gender],
        "Daily_Usage_Hours": [daily_usage],
        "Sleep_Hours": [sleep_hours],
        "Interllectual_Performance": [intellectual_performance],
        "Social_Interactions": [social_interactions],
        "Exercise_Hours": [exercise_hours],
        "Anxiety_Level": [anxiety],
        "Depression_Level": [depression],
        "Self_Esteem": [self_esteem],
        "Screen_Time_Before_Bed": [screen_before_bed],
        "Phone_Checks_Per_Day": [phone_checks],
        "Apps_Used_Daily": [apps_used],
        "Time_on_Social_Media": [social_media],
        "Time_on_Gaming": [gaming],
        "Time_on_Education": [education],
        "Phone_Usage_Purpose": [usage_purpose],
        "Family_Communication": [family_communication],
        "Weekend_Usage_Hours": [weekend_usage]
    })

    try:
        prediction = float(model.predict(input_data)[0])

        st.subheader("📊 Prediction Result")

        st.success("Prediction completed successfully!")

        st.metric(
            "Predicted Addiction Score",
            f"{prediction:.2f}"
        )

        if 1 <= prediction <= 10:
            st.progress(prediction / 10)
        else:
            st.warning("Prediction is outside the observed score range.")

        st.info(
            "This prediction is a machine learning estimate "
            "and should not be considered a clinical diagnosis."
        )

    except Exception as e:
        st.error(f"Prediction failed: {e}")

st.divider()

st.caption(
    "Mobile Usage Addiction Prediction | Machine Learning Project"
)
