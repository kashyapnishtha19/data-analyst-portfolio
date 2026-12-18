# Power BI DAX & Tableau Guide — Hospital ER Analysis

## Power BI DAX Measures
```dax
Total Patients = COUNT(er_visits[patient_id])
Avg Wait Time = AVERAGE(er_visits[wait_time_min])
Timely Visits % = DIVIDE(SUM(er_visits[seen_within_30m]), [Total Patients], 0)
Admission Rate = DIVIDE(SUM(er_visits[is_admitted]), [Total Patients], 0)
Avg Satisfaction = AVERAGE(er_visits[satisfaction_score])
```
