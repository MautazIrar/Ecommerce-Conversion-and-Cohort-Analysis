"""Reproduce published aggregate results from the authorized original Excel workbook."""
import argparse, csv
from collections import Counter, defaultdict
from datetime import date, datetime
from pathlib import Path
from openpyxl import load_workbook

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument("workbook",type=Path)
parser.add_argument("--out",type=Path,default=Path(__file__).parent)
args=parser.parse_args()
args.out.mkdir(parents=True,exist_ok=True)
w=load_workbook(args.workbook,read_only=True,data_only=True)
rows=iter(w["raw_user_activity"].values)
headers=next(rows)
idx={k:i for i,k in enumerate(headers) if k is not None}
stages=("view","shopping_cart","purchase")
users={k:set() for k in stages}
counts=Counter()
purchase_months=defaultdict(set)
dates=[]
excluded=0
for row in rows:
    if not any(v is not None for v in row): continue
    uid,event,day=(row[idx[k]] for k in ("user_id","event_type","event_date"))
    if not uid or event not in stages or not isinstance(day,(date,datetime)):
        excluded+=1
        continue
    users[event].add(uid)
    counts[event]+=1
    dates.append(day.date() if isinstance(day,datetime) else day)
    if event=="purchase":
        purchase_months[uid].add(day.year*12+day.month-1)
w.close()
def month_name(n):
    y,m=divmod(n,12)
    return f"{y:04d}-{m+1:02d}"
def write(name,headers,records):
    with (args.out/name).open("w",encoding="utf-8",newline="") as f:
        writer=csv.writer(f);writer.writerow(headers);writer.writerows(records)
base=len(users["view"])
funnel=[]
for i,s in enumerate(stages):
    n=len(users[s]); prior=len(users[stages[i-1]]) if i else None
    funnel.append((s,counts[s],n,round(n/base,8),round(n/prior,8) if prior else ""))
write("conversion_funnel.csv",["stage","event_rows","unique_users","ratio_to_view_count","ratio_to_previous_stage_count"],funnel)
latest=max(dates); last_month=latest.year*12+latest.month-1
sizes=Counter(); retained=Counter()
for months in purchase_months.values():
    first=min(months)
    sizes[first]+=1
    for m in months:retained[first,m-first]+=1
assert sum(sizes.values())==len(users["purchase"])
cohort=[]
for first,n in sorted(sizes.items()):
    for age in range(5):
        observable=first+age<=last_month
        active=retained[first,age] if observable else ""
        cohort.append((month_name(first),n,age,active,round(active/n,8) if observable else "", "observed" if observable else "not_observed"))
write("cohort_retention.csv",["first_observed_purchase_month","cohort_size","months_since_first_purchase","active_buyers","retention_rate","coverage"],cohort)
summary={
    "event_rows":sum(counts.values()),"excluded_invalid_rows":excluded,
    "first_observation_date":min(dates).isoformat(),"last_observation_date":latest.isoformat(),
    "unique_users_any_stage":len(set.union(*users.values())),
    "unique_viewers":base,"unique_cart_users":len(users["shopping_cart"]),
    "unique_purchasers":len(users["purchase"]),
    "purchasers_also_observed_cart":len(users["purchase"] & users["shopping_cart"]),
    "purchasers_also_observed_view":len(users["purchase"] & users["view"]),
    "users_observed_in_all_three_stages":len(set.intersection(*users.values())),
}
write("validation_summary.csv",["metric","value"],summary.items())
print(summary)
print(funnel)
for r in cohort:print(r)
