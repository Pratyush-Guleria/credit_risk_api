import json
import os
from datetime import datetime, timezone
from pathlib import Path

import joblib
import pandas as pd
from sklearn.metrics import f1_score


#* load data from holdout.csv
test = pd.read_csv("data/holdout.csv")


#* set features and target
X = test.drop(columns=["will_default"])
y = test["will_default"]


#* load current model (inside app/model/) and candidate model
current = joblib.load("app/model/credit_risk_final_model.pkl")
candidate = joblib.load("candidate/model.pkl")


#* calculate F1 score on defaulter class (will_default = 1)
f1_current = float(f1_score(y, current.predict(X), pos_label=1))
f1_candidate = float(f1_score(y, candidate.predict(X), pos_label=1))


#* promote candidate model only if it beats current by at least +0.01
MARGIN = 0.01
promote = f1_candidate >= f1_current + MARGIN


#* display scores and decision
print(f"current F1:   {f1_current:.4f}")
print(f"candidate F1: {f1_candidate:.4f}")
print("DECISION:", "PROMOTE" if promote else "REJECT (not better by enough)")


#* save metadata.json next to candidate/model.pkl
git_sha = os.environ.get("GITHUB_SHA", "local-dev")
now_utc = datetime.now(timezone.utc)
metadata = {
    "model_version": f"{now_utc.strftime('%Y-%m-%d')}-{git_sha[:7]}",
    "trained_at": now_utc.strftime("%Y-%m-%dT%H:%M:%SZ"),
    "git_sha": git_sha,
    "metric": "f1",
    "score": round(f1_candidate, 4),
    "previous_score": round(f1_current, 4),
    "train_rows": 1600,
    "data_snapshot": "synthetic credit-risk batch (seed-based)",
}
Path("candidate/metadata.json").write_text(json.dumps(metadata, indent=2) + "\n")


#* save promote=true or false in GITHUB_OUTPUT file
github_output = os.environ.get("GITHUB_OUTPUT")
if github_output:
    with open(github_output, "a") as f:
        f.write(f"promote={'true' if promote else 'false'}\n")
