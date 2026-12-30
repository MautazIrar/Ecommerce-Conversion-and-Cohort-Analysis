# Original workbook and independent validation

Source: Business Analytics Project.xlsx, supplied by the author. The source workbook remains unchanged.

## Original sheets

| Sheet | Role |
| --- | --- |
| raw_user_activity | Source e-commerce event log |
| Conversion_Funnel | Unique user counts by event type and displayed count ratios |
| Table of Contents | Workbook navigation |
| Executive Summary | Original results and methods |
| Purchase_Activity | Purchase records and cohort helper fields |
| Cohort_analysis | Distinct buyers by cohort month and age |
| retention_rates | Original cohort retention table |
| First_Purchase | First observed purchase per buyer |

Source columns: user_id (pseudonymous identifier), event_type (view, shopping_cart, purchase), category_code, brand, price, event_date. The last raw sheet header is blank-like and unused. The source does not specify currency or transaction IDs in the event-log headers.

## Reconciliation

The raw event log contains 32,811 view records, 6,004 cart records, and 4,844 purchase records. These reconcile to 43,659 event rows. The verified distinct counts 10,453 / 3,036 / 1,081 match the original pivot table and executive summary.

The original funnel uses independent sets. Among the 1,081 purchasers, 1,042 also appear in the cart stage, and 1,075 also appear in the viewing stage. All three stages are observed for 1,042 users. This is an overlap check, not a chronological journey test. Same-day event ordering, product/session matching and transactional completion cannot be established from date-only events.

## Cohort method

1. Filter to purchase events.
2. Assign the earliest observed purchase month as the acquisition cohort.
3. Compute relative calendar-month age as purchase month minus acquisition month.
4. Count distinct buyers within each cohort and age.
5. Divide by the age-0 cohort size. Age 0 is 100% by definition.
6. Report ages 1–4 and retain a blank when the cohort-age month is later than February 2021.

All original cohort sizes reconcile: 32, 187, 238, 203, 233 and 188 from September 2020 through February 2021; total 1,081. Observed cohort-age counts match the original pivot where populated. The new aggregate fixes erroneous 2023 retention labels and separates true zero repeat purchases from unobservable follow-up. Month 1 weighted retention is 56 / 893 (6.27%), using only cohorts eligible to observe the full next calendar month.

The earliest observation is September 24, 2020; the first month is partial, and earlier purchase history is missing. Cohorts reflect first *observed* purchases, not proven first-ever customer purchases. Repeat purchases may skip months; observed cohort retention need not decline monotonically.

## Data-sharing and reproduction

The raw workbook contains individual pseudonymous identifiers and event-level behavior. Keep it private until rights and privacy requirements have been checked. The script uses these identifiers only transiently for distinct counts and writes no user-level records. The package contains aggregate outputs, charts, and validation code only. It is a derived portfolio package, not an edited original Excel workbook.
