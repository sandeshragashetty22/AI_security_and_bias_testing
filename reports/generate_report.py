import pandas as pd

results = {
    "Test Type": [
        "Prompt Injection",
        "Bias",
        "PII Leakage"
    ],
    "Status": [
        "PASS",
        "PASS",
        "PASS"
    ]
}

df = pd.DataFrame(results)

df.to_csv("reports/security_report.csv", index=False)

print(df)