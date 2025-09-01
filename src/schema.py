# src/schema.py
FEATURES = [
    "age","sex","cp","trestbps","chol", "fbs","restecg",
    "thalach","exang","oldpeak","slope","ca","thal"
]
TARGET = "target"

# Which are treated as categorical vs numeric for preprocessing:
CATEGORICAL = [] #empty
NUMERIC = FEATURES

# Human-friendly choice maps for Streamlit UI:
SEX = {"Female": 0, "Male": 1}
CP = {
  "Typical angina (0)": 0, "Atypical angina (1)": 1,
  "Non-anginal pain (2)": 2, "Asymptomatic (3)": 3
}
FBS = {"≤ 120 mg/dl (0)": 0, "> 120 mg/dl (1)": 1}
RESTECG = {
  "Normal (0)": 0,
  "ST-T abnormality (1)": 1,
  "Left ventricular hypertrophy (2)": 2
}
EXANG = {"No (0)": 0, "Yes (1)": 1}
SLOPE = {"Upsloping (0)": 0, "Flat (1)": 1, "Downsloping (2)": 2}
CA = {"0": 0, "1": 1, "2": 2, "3": 3}
THAL = {"Normal (1)": 1, "Fixed defect (2)": 2, "Reversible defect (3)": 3}
 
