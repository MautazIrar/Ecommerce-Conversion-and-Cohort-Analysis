# E-commerce Conversion Funnel and Cohort Retention Analysis

![Microsoft Excel](https://img.shields.io/badge/Microsoft%20Excel-217346?style=flat-square&logo=microsoftexcel&logoColor=white)

**Primary analytics tool:** Excel / Google Sheets (spreadsheet analytics, pivot tables and cohort analysis)

**Mautaz Irar | TripleTen Business Intelligence Analytics academic project**

This project examines e-commerce website activity to identify gaps between browsing, shopping cart activity and purchases, then measures repeat purchase behavior across monthly customer cohorts.

**Observation period:** September 24, 2020 to February 28, 2021.

## Key results

| Metric | Verified result |
| --- | ---: |
| Event records | 43,659 |
| Distinct users across all stages | 10,459 |
| Unique product viewers | 10,453 |
| Unique cart users | 3,036 |
| Unique purchasers | 1,081 |
| Cart count / view count | 29.04% |
| Purchase count / cart count | 35.61% |
| Purchase count / view count | 10.34% |
| Eligible cohorts' weighted month-1 repeat purchase rate | 56 / 893 = 6.27% |

The first three funnel ratios reproduce the original workbook. They compare distinct stage counts, not necessarily the same users progressing in chronological order.

## Business questions

- How many distinct users participated at each stage of website activity?
- Which stages have the largest relative differences in user counts?
- How frequently do customers make another purchase in a later calendar month?
- How do repeat-purchase patterns vary across acquisition cohorts?

## Conversion funnel

![Unique users by activity stage and percentage of view count](Conversion_Funnel.png)

The original spreadsheet reports 29.04% for view-to-cart and 35.61% for cart-to-purchase, with an overall purchase/view count ratio of 10.34%.

Independent validation found that 1,042 of 1,081 purchasers were also observed in both earlier event types, and 1,075 were observed in the view stage. Therefore, stage-count ratios are useful descriptive indicators but not verified sequential conversion rates. The data records dates rather than precise event timestamps.

A next step is to instrument sessions, event timestamps and consistent user IDs to calculate an ordered funnel and isolate where customers abandon their journeys.

## Monthly repeat-purchase cohort analysis

![Corrected first-observed purchase cohort heatmap with future months masked](Cohort_Retention_Heatmap.png)

Cohorts are based on the month of each user's first *observed* purchase in the dataset. Retention is the percentage of that cohort making at least one purchase in each later calendar month. A user may skip a month and purchase again later; this is not a continuous subscription-survival metric.

- One-month repeat purchase rates range from 4.43% to 12.50% in observable cohorts.
- Across the five eligible cohorts, 56 of 893 users made a purchase one month after their first observed purchase (6.27%).
- September 2020 has only 32 buyers and a partial initial observation month, so comparisons with later cohorts should be treated cautiously.
- The February 2021 cohort has no observable follow-up month.
- The original retention worksheet contained 2023 date labels despite the source and cohort pivot table covering 2020–2021. The derived results and chart use verified dates and retain true zeros only where a follow-up month exists.

## Tools and methods

- Excel / Google Sheets: original pivot tables, unique user counts, first-purchase dates, cohort age and retention calculations.
- Supplemental Python validation: independently read event records and regenerated aggregate results; the source workbook was not altered.
- Matplotlib: new funnel and cohort heatmap visualizations for portfolio presentation.
- Business analytics: customer behavior, funnel measurement, retention and recommendations.

## Business recommendations

1. **Investigate purchase intent:** use an ordered, session-aware funnel to quantify genuine browse-to-cart and cart-to-purchase abandonment. Test changes to product information, checkout clarity and friction.
2. **Encourage repeat purchases:** test follow-up communications or relevant offers, with applicable consent, then measure subsequent purchase activity by cohort.
3. **Compare mature cohorts:** benchmark retention at identical cohort ages and exclude unobservable follow-up periods.
4. **Collect stronger instrumentation:** capture event timestamps, session IDs, transaction identifiers, channels and promotion exposure.

Recommendations are hypotheses, not measured intervention results.

## Reproduce the supplemental analysis

Use the authorized private original workbook, Business Analytics Project.xlsx:

```sh
python -m pip install -r requirements.txt
python validate.py "/path/to/Business Analytics Project.xlsx"
python create_charts.py
```

[Conversion funnel data](conversion_funnel.csv) | [Cohort retention data](cohort_retention.csv) | [Validation summary](validation_summary.csv) | [Methodology and source schema](Methodology_and_Validation.md)

The original workbook includes pseudonymous user IDs and row-level product browsing and purchase events. It is intentionally excluded from the public-facing package pending data-sharing permission and privacy review. The aggregate CSVs can be opened in Excel, and the Python script regenerates them from the authorized local workbook.

## Attribution

This was a TripleTen academic project. The original spreadsheet analysis and later portfolio validation are distinguished above. It is not an analysis commissioned by an e-commerce company.

[GitHub upload instructions](UPLOAD_INSTRUCTIONS.md)
