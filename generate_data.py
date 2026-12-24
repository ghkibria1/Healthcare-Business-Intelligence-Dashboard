import numpy as np
import pandas as pd
from pathlib import Path

rng = np.random.default_rng(42)
n = 6000
dates = pd.to_datetime(rng.choice(pd.date_range("2024-01-01", "2025-12-31", freq="D"), size=n))
departments = np.array(["Emergency", "Cardiology", "Orthopaedics", "General Medicine", "Paediatrics", "Maternity"])
dept = rng.choice(departments, size=n, p=[.25,.15,.14,.22,.13,.11])
age = rng.integers(1, 91, size=n)
gender = rng.choice(["Female", "Male", "Other / Not recorded"], size=n, p=[.51,.47,.02])
visit_type = rng.choice(["Emergency", "Outpatient", "Inpatient"], size=n, p=[.30,.45,.25])
wait = np.clip(rng.gamma(2.2, 24, size=n) + np.where(visit_type=="Emergency", 15, 0), 3, 360).round(0)
los = np.where(visit_type=="Inpatient", np.clip(rng.gamma(2.2, 2.0, size=n), .5, 20), 0).round(1)
admitted = np.where(visit_type=="Inpatient", "Yes", np.where((visit_type=="Emergency") & (rng.random(n)<.28), "Yes", "No"))
readmit = np.where((admitted=="Yes") & (rng.random(n)<.12), "Yes", "No")
charges = (rng.normal(450, 140, size=n) + np.where(visit_type=="Inpatient", los*260, 0) + np.where(dept=="Cardiology", 180, 0)).clip(50, 9000).round(2)
satisfaction = np.clip((5.2 - wait/150 - np.maximum(los-3,0)*.08 + rng.normal(0,.55,n)), 1, 5).round(1)
df = pd.DataFrame({
    "encounter_id":[f"ENC{i:05d}" for i in range(1,n+1)],
    "visit_date":pd.to_datetime(dates).strftime("%Y-%m-%d"),
    "department":dept, "age":age, "gender":gender, "visit_type":visit_type,
    "waiting_time_minutes":wait.astype(int), "length_of_stay_days":los,
    "admitted":admitted, "readmitted_30d":readmit,
    "total_charge_gbp":charges, "satisfaction_score":satisfaction
})
out = Path(__file__).parent / "data" / "healthcare_encounters.csv"
out.parent.mkdir(exist_ok=True)
df.to_csv(out, index=False)
print(f"Created {len(df):,} synthetic encounters at {out}")
