"""Generate the SYNTHETIC outpatient appointments dataset (seed 42, 5,000 rows).

No real patient data. Referral-to-treatment waits are simulated per
specialty from lognormal distributions; urgent referrals wait less, and
the chance of a DNA (did not attend) rises with the length of the wait.
"""
import numpy as np
import pandas as pd
import pathlib

np.random.seed(42)
root = pathlib.Path(__file__).parent
(root / "data").mkdir(exist_ok=True)

n = 5000
specialties = [
    "Cardiology", "Orthopaedics", "Ophthalmology", "Dermatology",
    "ENT", "Gastroenterology", "Neurology", "General Surgery",
]
spec_p = [0.16, 0.18, 0.14, 0.12, 0.10, 0.11, 0.09, 0.10]
# Median RTT wait in days per specialty (synthetic planning figures)
spec_median = {
    "Cardiology": 70, "Orthopaedics": 120, "Ophthalmology": 95,
    "Dermatology": 60, "ENT": 85, "Gastroenterology": 75,
    "Neurology": 90, "General Surgery": 65,
}
specialty = np.random.choice(specialties, size=n, p=spec_p)
clinics = ["City General", "Riverside", "Northgate", "Westfield", "Southbank"]
clinic = np.random.choice(clinics, size=n)
months = [f"2025-{m:02d}" for m in range(1, 13)]
month = np.random.choice(months, size=n)
month_idx = np.array([int(m[-2:]) for m in month])
priority = np.where(np.random.random(n) < 0.22, "Urgent", "Routine")

median_wait = np.array([spec_median[s] for s in specialty], dtype=float)
# Waits drift up slightly across the year; urgent referrals wait about 55% as long
median_wait = median_wait * (1 + 0.02 * (month_idx - 1))
median_wait = np.where(priority == "Urgent", median_wait * 0.55, median_wait)
wait_days = np.random.lognormal(mean=np.log(median_wait), sigma=0.55).round(0).clip(1, 400).astype(int)

# DNA probability: base 7%, rising with wait length
dna_prob = np.clip(0.07 + 0.0006 * wait_days, 0, 0.35)
dna = (np.random.random(n) < dna_prob).astype(int)

df = pd.DataFrame(
    {
        "appointment_id": [f"A{10001 + i}" for i in range(n)],
        "specialty": specialty,
        "clinic": clinic,
        "month": month,
        "referral_priority": priority,
        "wait_days": wait_days,
        "dna": dna,
    }
)
df.to_csv(root / "data" / "appointments.csv", index=False)
print(f"Wrote {len(df)} rows, mean wait {df.wait_days.mean():.2f} days, DNA rate {df.dna.mean():.4f}")
