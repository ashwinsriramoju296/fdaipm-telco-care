# FDAIPM · Bahrain telecom operator · Care-queue churn triage

**Simulated client deployment. No real client. Dataset is public sample data used as simulated client data.**

## Archetype
Bahrain telecom operator. Entry point: customer care queue and retention desk.

## What this is
A prototype of the AI panel that sits inside the care agent's ticket view. For each inbound retention ticket the panel shows:
1. Risk band (low / watch / high) from a churn model.
2. Reason codes: contract type, tenure, monthly charges, services held, ticket count.
3. One next best action: hold, offer, escalate.
4. Outcome field so the agent's decision is written back for retraining.

## Dataset
Kaggle **Telco Customer Churn** (IBM sample): 7,043 records, 21 columns, fictional telco customers. Fields include tenure, contract, monthly charges, services and the churn flag. Used as simulated client data.
https://www.kaggle.com/datasets/blastchar/telco-customer-churn

## Files
- `schema.sql` — Neon Postgres tables: care_queue, risk_scores, agent_outcomes
- `score.py` — loads the CSV, fits a baseline churn model, writes risk band and action per customer

## Run
```
pip install -r requirements.txt
python score.py --csv telco_customer_churn.csv --out scores.csv
```

## Status
Repo PASS. Hosted inside a real CRM: not possible here. Embedded live link: FAIL. Shadow-mode plan is in the Notion deployment doc.

## Limitations
- Public sample data, not the operator's subscribers.
- No uplift model yet: next best action is a rule over risk band and value. Uplift must be learned from agent outcomes during shadow mode.