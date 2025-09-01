# app.py
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path
from src.schema import FEATURES, SEX, CP, FBS, RESTECG, EXANG, SLOPE, CA, THAL

st.set_page_config(page_title="Heart Disease Prediction", page_icon="🫀", layout="centered")
st.title("🫀Heart Disease Prediction")

@st.cache_resource
def load_model():
    p = Path("models/pipeline.pkl")
    if not p.exists():
        st.error("Model not found. Run src/train_pipeline.py to create models/pipeline.pkl")
        st.stop()
    return joblib.load(p)

model = load_model()
st.write("This demo is for educational purposes only — not medical advice.")

tab1, tab2 = st.tabs(["Single Prediction", "Batch CSV"])

with tab1:
    with st.form("single"):
        c1, c2 = st.columns(2)
        with c1:
            age = st.number_input("Age", min_value=1, max_value=120, value=55)
            sex = st.selectbox("Sex", list(SEX.keys()))
            cp = st.selectbox("Chest Pain Type", list(CP.keys()))
            trestbps = st.number_input("Resting BP (mm Hg)", min_value=50, max_value=300, value=130)
            chol = st.number_input("Cholesterol (mg/dl)", min_value=50, max_value=700, value=240)
            fbs = st.selectbox("Fasting Blood Sugar", list(FBS.keys()))
        with c2:
            restecg = st.selectbox("Resting ECG", list(RESTECG.keys()))
            thalach = st.number_input("Max Heart Rate Achieved", min_value=50, max_value=250, value=150)
            exang = st.selectbox("Exercise Induced Angina", list(EXANG.keys()))
            oldpeak = st.number_input("ST Depression (oldpeak)", min_value=0.0, max_value=10.0, value=1.0, step=0.1)
            slope = st.selectbox("Slope", list(SLOPE.keys()))
            ca = st.selectbox("Number of major vessels (0-3)", list(CA.keys()))
            thal = st.selectbox("Thalassemia", list(THAL.keys()))
        threshold = st.slider("Decision threshold (probability for 'disease')", 0.1, 0.9, 0.5, 0.05)
        submitted = st.form_submit_button("Predict")

    if submitted:
        row = {
            "age": age,
            "sex": SEX[sex],
            "cp": CP[cp],
            "trestbps": trestbps,
            "chol": chol,
            "fbs": FBS[fbs],
            "restecg": RESTECG[restecg],
            "thalach": thalach,
            "exang": EXANG[exang],
            "oldpeak": oldpeak,
            "slope": SLOPE[slope],
            "ca": CA[ca],
            "thal": THAL[thal],
        }
        X = pd.DataFrame([row], columns=FEATURES)
        proba = model.predict_proba(X)[0,1] if hasattr(model, "predict_proba") else None
        pred = int(proba >= threshold) if proba is not None else int(model.predict(X)[0])
        if pred == 1:
            st.error(f"⚠️ At risk of heart disease — probability {proba:.2f}" if proba is not None else "⚠️ At risk")
        else:
            st.success(f"✅ No heart disease detected — probability {1-proba:.2f}" if proba is not None else "✅ No disease")
        with st.expander("Input used (for debugging)"):
            st.write(X)

with tab2:
    st.write("Upload a CSV with columns (exact names):")
    st.code(", ".join(FEATURES))
    sample = pd.DataFrame([{
        "age":57,"sex":1,"cp":2,"trestbps":130,"chol":250,"fbs":0,"restecg":1,
        "thalach":150,"exang":0,"oldpeak":1.3,"slope":1,"ca":0,"thal":2
    }])
    st.download_button("Download sample.csv", data=sample.to_csv(index=False), file_name="sample.csv")
    file = st.file_uploader("Upload CSV", type=["csv"])
    if file is not None:
        df = pd.read_csv(file)
        missing = [c for c in FEATURES if c not in df.columns]
        if missing:
            st.error(f"Missing columns: {missing}")
        else:
            probs = model.predict_proba(df[FEATURES])[:,1] if hasattr(model, "predict_proba") else None
            preds = (probs >= 0.5).astype(int) if probs is not None else model.predict(df[FEATURES])
            out = df.copy()
            if probs is not None:
                out["probability"] = probs
            out["prediction"] = preds
            st.write(out.head(20))
            st.download_button("Download predictions.csv", out.to_csv(index=False), "predictions.csv", "text/csv")

st.caption("Educational demo only. Not for clinical use.")
 
