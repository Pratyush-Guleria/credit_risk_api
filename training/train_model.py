import argparse
import sys
from pathlib import Path

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
from sklearn.model_selection import GridSearchCV, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


def main() -> None:
    parser = argparse.ArgumentParser(description="Train candidate credit risk model.")
    parser.add_argument("--data", type=Path, default=Path("data/train.csv"))
    parser.add_argument("--output", type=Path, default=Path("candidate"))
    args = parser.parse_args()

    #* if training CSV is missing
    if not args.data.exists():
        print(f"🔴 ERROR: Dataset not found at {args.data}", file=sys.stderr)
        sys.exit(1)

    #* Read generated training CSV instead of hardcoded rows 
    df = pd.read_csv(args.data)



    #* ======================================
    #*     Checking Balance in DataSet
    #* ======================================
    print("="*50)

    print("🔹 Checking Balance in DataSet\n")

    print(df["will_default"].value_counts())

    print("="*50, "\n")



    #* ===============================================
    #*      Separating features(X) and target(y)
    #* ===============================================
    X = df.drop(columns=["will_default"])
    y = df["will_default"]



    #* ==========================================================
    #*       Standard Split (80% Training and 20% Testing)
    #* ==========================================================
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)




    #* ==================================================================
    #*   Creating Pipeline (StandardScaler + RandomForestClassifier)
    #* ==================================================================
    pipeline = Pipeline([
        ("scaler", StandardScaler()),
        ("random_forest_model", RandomForestClassifier(random_state=42))
    ])




    #* =======================================================
    #*           Using GridSearchCV with pipeline
    #* =======================================================
    param_grid = {
        "random_forest_model__n_estimators": [50, 100, 150, 200, 250, 300],
        "random_forest_model__max_depth"         : [3, 5, None]
    }

    grid_search = GridSearchCV(pipeline, param_grid, cv=5)
    grid_search.fit(X_train, y_train)



    #* =======================================================
    #*           Best Pipeline Evaluation Report 
    #* =======================================================
    best_pipeline = grid_search.best_estimator_


    #* Prediction by best model on Testing DataSet
    best_pipeline_pred = best_pipeline.predict(X_test)

    print("="*50)
    print("🔹 Best Pipeline Evaluation Report\n")
    print(classification_report(y_test, best_pipeline_pred))
    print("="*50, "\n")



    #* Save candidate model to candidate/model.pkl (NOT over live app/model/)
    candidate_path = args.output / "model.pkl"
    candidate_path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(best_pipeline, candidate_path)
    print("✅ Model Saved Successfully\n")
    print(f"🛣️ Candidate Model saved Path: {candidate_path}")


if __name__ == "__main__":
    main()