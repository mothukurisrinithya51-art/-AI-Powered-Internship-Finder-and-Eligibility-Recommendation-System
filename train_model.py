import os
import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

DATA_PATH = "internship_training_data.csv"
MODEL_PATH = "eligibility_model.pkl"

FEATURE_COLS = [
    "cgpa",
    "skills_score",
    "projects_count",
    "coding_score",
    "communication_score",
    "min_cgpa_req",
    "min_skill_req",
]


def create_sample_dataset(path: str) -> pd.DataFrame:
    rng = np.random.default_rng(42)
    rows = 600

    cgpa = np.round(rng.uniform(5.5, 10.0, rows), 2)
    skills_score = np.round(rng.uniform(35.0, 100.0, rows), 1)
    projects_count = rng.integers(0, 7, rows)
    coding_score = np.round(rng.uniform(30.0, 100.0, rows), 1)
    communication_score = np.round(rng.uniform(40.0, 100.0, rows), 1)

    min_cgpa_req = np.round(rng.choice([6.5, 7.0, 7.5, 8.0, 8.5], rows), 1)
    min_skill_req = np.round(rng.choice([55.0, 65.0, 75.0, 80.0], rows), 1)

    readiness = (
        (cgpa - min_cgpa_req) * 18.0
        + (skills_score - min_skill_req) * 0.65
        + projects_count * 5.0
        + coding_score * 0.25
        + communication_score * 0.15
        + rng.normal(0, 6.0, rows)
    )
    eligible = (readiness >= 38.0).astype(int)

    df = pd.DataFrame(
        {
            "cgpa": cgpa,
            "skills_score": skills_score,
            "projects_count": projects_count,
            "coding_score": coding_score,
            "communication_score": communication_score,
            "min_cgpa_req": min_cgpa_req,
            "min_skill_req": min_skill_req,
            "eligible": eligible,
        }
    )
    df.to_csv(path, index=False)
    return df


def main() -> None:
    if os.path.exists(DATA_PATH):
        df = pd.read_csv(DATA_PATH)
    else:
        df = create_sample_dataset(DATA_PATH)

    X = df[FEATURE_COLS]
    y = df["eligible"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    model = RandomForestClassifier(n_estimators=180, random_state=42)
    model.fit(X_train, y_train)

    preds = model.predict(X_test)
    acc = accuracy_score(y_test, preds)

    joblib.dump(model, MODEL_PATH)
    print(f"Model saved to {MODEL_PATH}")
    print(f"Test Accuracy: {acc:.4f}")


if __name__ == "__main__":
    main()