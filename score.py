"""FDAIPM telco care triage. Simulated client deployment on public sample data."""
import argparse

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OrdinalEncoder

CAT = [
    "gender", "Partner", "Dependents", "PhoneService", "MultipleLines",
    "InternetService", "OnlineSecurity", "OnlineBackup", "DeviceProtection",
    "TechSupport", "StreamingTV", "StreamingMovies", "Contract",
    "PaperlessBilling", "PaymentMethod",
]
NUM = ["SeniorCitizen", "tenure", "MonthlyCharges", "TotalCharges"]


def band(p: float) -> str:
    if p >= 0.65:
        return "high"
    if p >= 0.35:
        return "watch"
    return "low"


def action(p: float, monthly: float, contract: str) -> str:
    if p >= 0.65 and monthly >= 70:
        return "escalate"
    if p >= 0.65 or (p >= 0.35 and contract == "Month-to-month"):
        return "offer"
    return "hold"


def reason_codes(row) -> list[str]:
    out = []
    if row.get("Contract") == "Month-to-month":
        out.append("month-to-month contract")
    if row.get("tenure", 0) <= 6:
        out.append("tenure under 6 months")
    if row.get("MonthlyCharges", 0) >= 70:
        out.append("high monthly charge")
    if row.get("TechSupport") == "No":
        out.append("no tech support add-on")
    if row.get("InternetService") == "Fiber optic":
        out.append("fibre only service mix")
    return out[:3]


def main(csv_path: str, out_path: str):
    df = pd.read_csv(csv_path)
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce").fillna(0)
    y = (df["Churn"] == "Yes").astype(int)
    pre = ColumnTransformer(
        [
            ("cat", OrdinalEncoder(handle_unknown="use_encoded_value", unknown_value=-1), CAT),
            ("num", "passthrough", NUM),
        ]
    )
    model = Pipeline([("pre", pre), ("clf", GradientBoostingClassifier(random_state=0))])
    model.fit(df[CAT + NUM], y)
    prob = model.predict_proba(df[CAT + NUM])[:, 1]
    out = pd.DataFrame(
        {
            "customerID": df["customerID"],
            "score": prob.round(4),
            "band": [band(p) for p in prob],
            "action": [action(p, m, c) for p, m, c in zip(prob, df["MonthlyCharges"], df["Contract"])],
            "reason_codes": [reason_codes(r) for _, r in df.iterrows()],
        }
    )
    out.to_csv(out_path, index=False)
    print(f"wrote {len(out)} scores -> {out_path}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", required=True)
    ap.add_argument("--out", default="scores.csv")
    a = ap.parse_args()
    main(a.csv, a.out)
