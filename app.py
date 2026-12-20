import streamlit as st
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score

st.set_page_config(page_title="Student Performance Predictor", page_icon="🎓", layout="wide")

st.title("🎓 Student Performance Prediction")
st.write("Predict an estimated student final score using study habits and previous scores.")
st.info("This is a learning/demo project. Its small sample dataset is illustrative, so predictions are not suitable for real academic decisions.")

@st.cache_data
def load_data():
    return pd.read_csv("student_performance.csv")

data = load_data()
features = [
    "study_hours_per_day", "internet_access", "parent_support",
    "extracurricular", "attendance_percent",
    "previous_math_score", "previous_english_score"
]
X = data[features]
y = data["final_score"]

model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X, y)

st.subheader("Enter student information")
col1, col2 = st.columns(2)

with col1:
    study_hours = st.slider("Study hours per day", 0.0, 12.0, 3.0, 0.5)
    attendance = st.slider("Attendance (%)", 0, 100, 80)
    math_score = st.slider("Previous Math score", 0, 100, 65)
    internet = st.selectbox("Internet access at home?", ["Yes", "No"])

with col2:
    english_score = st.slider("Previous English score", 0, 100, 65)
    support = st.selectbox("Parent/guardian support", ["Yes", "No"])
    extracurricular = st.selectbox("Participates in extracurricular activities?", ["Yes", "No"])

if st.button("Predict final score", type="primary"):
    student = pd.DataFrame([{
        "study_hours_per_day": study_hours,
        "internet_access": 1 if internet == "Yes" else 0,
        "parent_support": 1 if support == "Yes" else 0,
        "extracurricular": 1 if extracurricular == "Yes" else 0,
        "attendance_percent": attendance,
        "previous_math_score": math_score,
        "previous_english_score": english_score
    }])
    prediction = float(model.predict(student[features])[0])
    prediction = max(0, min(100, prediction))
    st.metric("Estimated final score", f"{prediction:.1f} / 100")
    if prediction >= 80:
        st.success("Estimated result: High performance")
    elif prediction >= 60:
        st.warning("Estimated result: Moderate performance")
    else:
        st.error("Estimated result: Needs additional academic support")

st.divider()
st.subheader("Dataset preview")
st.dataframe(data, use_container_width=True)

st.subheader("Dataset overview")
a, b, c = st.columns(3)
a.metric("Students in sample", len(data))
b.metric("Average final score", f"{data['final_score'].mean():.1f}")
c.metric("Highest final score", f"{data['final_score'].max():.0f}")

st.caption("Model: Random Forest Regressor | Built with Python, pandas, scikit-learn and Streamlit.")
