# Power BI DAX & Tableau Guide — Insurance Risk & Claims

## Power BI DAX Measures
```dax
Total Premiums = SUM(insurance_claims[annual_premium])
Total Claims Paid = SUM(insurance_claims[claim_paid])
Loss Ratio = DIVIDE([Total Claims Paid], [Total Premiums], 0)
Claim Frequency = DIVIDE(SUM(insurance_claims[claim_filed]), COUNT(insurance_claims[policy_id]), 0)
Flagged Claims = SUM(insurance_claims[fraud_flag])
```
