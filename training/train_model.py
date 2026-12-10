from pathlib import Path

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
from sklearn.model_selection import GridSearchCV, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

#* get root directory path
ROOT_DIR = Path(__file__).resolve().parents[1]

#* set up model path
MODEL_PATH = ROOT_DIR / "app" / "model" / "credit_risk_final_model.pkl"

#* create model directory if it does not exist
MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)


# DataSet
data = {
    "income": [25000, 45000, 60000, 30000, 80000, 35000, 55000, 90000, 28000, 65000,
               40000, 75000, 32000, 50000, 85000, 27000, 70000, 48000, 38000, 95000],
    "credit_score": [580, 650, 700, 600, 780, 620, 680, 800, 590, 710,
                      640, 760, 610, 670, 790, 585, 730, 655, 630, 810],
    "existing_loans": [3, 1, 1, 4, 0, 2, 1, 0, 3, 1, 2, 0, 3, 1, 0, 4, 0, 2, 2, 0],
    "will_default": [1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 1, 0, 0, 1, 0, 1, 1, 0]
}

# Converting to DataFrame
df = pd.DataFrame(data)



# ======================================
#     Checking Balance in DataSet
# ======================================
print("="*50)

print("🔹 Checking Balance in DataSet\n")

print(df["will_default"].value_counts())

print("="*50, "\n")



# ===============================================
#      Separating features(X) and target(y)
# ===============================================
X = df.drop(columns=["will_default"])
y = df["will_default"]



# ==========================================================
#       Standard Split (80% Training and 20% Testing)
# ==========================================================
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)




# ==================================================================
#   Creating Pipeline (StandardScaler + RandomForestClassifier)
# ==================================================================
pipeline = Pipeline([
    ("scaler", StandardScaler()),
    ("random_forest_model", RandomForestClassifier(random_state=42))
])




# =======================================================
#           Using GridSearchCV with pipeline
# =======================================================
param_grid = {
    "random_forest_model__n_estimators": [50, 100, 150, 200, 250, 300],
    "random_forest_model__max_depth"         : [3, 5, None]
}

grid_search = GridSearchCV(pipeline, param_grid, cv=5)
grid_search.fit(X_train, y_train)



# =======================================================
#           Best Pipeline Evaluation Report 
# =======================================================
best_pipeline = grid_search.best_estimator_


# Prediction by best model on Testing DataSet
best_pipeline_pred = best_pipeline.predict(X_test)

print("="*50)
print("🔹 Best Pipeline Evaluation Report\n")
print(classification_report(y_test, best_pipeline_pred))
print("="*50, "\n")



# ====================================================
#            Saving Best Pipeline
# ===================================================
joblib.dump(best_pipeline, MODEL_PATH)
print("✅ Model Saved Successfully\n")
print(f"🤖 Model saved Path :{MODEL_PATH}")