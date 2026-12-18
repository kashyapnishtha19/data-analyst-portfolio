# Power BI DAX & Tableau Guide — Bank Loan Analysis

## Power BI DAX Measures
```dax
Total Loan Applications = COUNT(bank_loan[loan_id])
Total Funded Amount = SUM(bank_loan[loan_amount])
Total Amount Received = SUM(bank_loan[total_payment])
Avg Interest Rate = AVERAGE(bank_loan[int_rate])
Avg DTI = AVERAGE(bank_loan[dti])

Good Loan % =
DIVIDE(
    CALCULATE([Total Loan Applications], bank_loan[loan_quality] = "Good Loan"),
    [Total Loan Applications],
    0
)
Bad Loan % = 1 - [Good Loan %]
Good Loan Funded = CALCULATE([Total Funded Amount], bank_loan[loan_quality] = "Good Loan")
Bad Loan Funded = CALCULATE([Total Funded Amount], bank_loan[loan_quality] = "Bad Loan")
```

## Tableau Calculated Fields
```tableau
// Good Loan %
SUM(IF [loan_quality] = "Good Loan" THEN 1 ELSE 0 END) / COUNT([loan_id])

// Recovery Ratio
SUM([total_payment]) / SUM([loan_amount])
```
