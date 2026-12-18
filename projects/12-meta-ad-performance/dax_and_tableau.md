# Power BI DAX & Tableau Guide — Meta Ad Performance

## Power BI DAX Measures
```dax
Total Spend = SUM(meta_ads[spend])
Total Revenue = SUM(meta_ads[revenue])
Total Clicks = SUM(meta_ads[clicks])
Total Impressions = SUM(meta_ads[impressions])
CTR = DIVIDE([Total Clicks], [Total Impressions], 0)
CPC = DIVIDE([Total Spend], [Total Clicks], 0)
CPM = DIVIDE([Total Spend], [Total Impressions], 0) * 1000
ROAS = DIVIDE([Total Revenue], [Total Spend], 0)
CPA = DIVIDE([Total Spend], SUM(meta_ads[conversions]), 0)
```
