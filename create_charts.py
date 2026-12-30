"""Generate the portfolio chart images from aggregate CSV outputs."""
import csv
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Rectangle

p=Path(__file__).parent
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":12,"text.color":"#233B50","axes.labelcolor":"#233B50","axes.edgecolor":"#CAD6DF"})
with (p/"conversion_funnel.csv").open() as f: data=list(csv.DictReader(f))
labels=["Product views","Shopping cart","Purchases"]
counts=[int(r["unique_users"]) for r in data]
ratios=[float(r["ratio_to_view_count"]) for r in data]
fig,ax=plt.subplots(figsize=(10.5,4.5),facecolor="white")
fig.text(.07,.92,"E-commerce activity funnel",fontsize=23,fontweight="bold")
fig.text(.07,.855,"Distinct users by event type | 24 Sep 2020 – 28 Feb 2021",fontsize=12,color="#526B7D")
fig.subplots_adjust(left=.24,right=.93,top=.76,bottom=.20)
colors=["#233B50","#336B87","#6496AF"]
ax.barh(labels,counts,color=colors,height=.55)
ax.invert_yaxis()
ax.set_xlim(0,12500)
for i,(n,r) in enumerate(zip(counts,ratios)):
    ax.text(n+170,i,f"{n:,}  ({r:.2%})",va="center",fontsize=13,fontweight="bold")
ax.set_xticks([0,2500,5000,7500,10000],["0","2,500","5,000","7,500","10,000"])
ax.tick_params(axis="both",length=0,pad=8)
ax.set_axisbelow(True);ax.grid(axis="x",color="#E8EEF1")
for s in ax.spines.values():s.set_visible(False)
fig.text(.07,.075,"Percentages use the unique viewer count as denominator. Events are not verified sequential journeys.",fontsize=10,color="#526B7D")
fig.savefig(p/"Conversion_Funnel.png",dpi=170,bbox_inches="tight",facecolor="white")
plt.close(fig)
with (p/"cohort_retention.csv").open() as f: rows=list(csv.DictReader(f))
months=sorted({r["first_observed_purchase_month"] for r in rows})
sizes={r["first_observed_purchase_month"]:int(r["cohort_size"]) for r in rows}
ages=range(1,5)
matrix=np.full((len(months),4),np.nan)
for r in rows:
    a=int(r["months_since_first_purchase"])
    if a in ages and r["coverage"]=="observed":
        matrix[months.index(r["first_observed_purchase_month"]),a-1]=float(r["retention_rate"])
cmap=LinearSegmentedColormap.from_list("retention",["#EDF5F8","#9BC4D5","#336B87","#233B50"])
cmap.set_bad("#ECEFF1")
fig,ax=plt.subplots(figsize=(10.5,6),facecolor="white")
fig.text(.06,.93,"Repeat-purchase retention by cohort",fontsize=23,fontweight="bold")
fig.text(.06,.87,"First observed purchase month | share of original cohort purchasing again",fontsize=12,color="#526B7D")
fig.subplots_adjust(left=.25,right=.90,top=.77,bottom=.18)
im=ax.imshow(np.ma.masked_invalid(matrix),cmap=cmap,vmin=0,vmax=.125,aspect="auto")
ax.set_xticks(range(4),[f"Month {a}" for a in ages]);ax.xaxis.tick_top()
ax.set_yticks(range(len(months)),[f"{m}  (n={sizes[m]})" for m in months])
ax.tick_params(axis="both",length=0,pad=10)
for i in range(len(months)):
 for j in range(4):
    val=matrix[i,j]
    txt="—" if np.isnan(val) else f"{val:.2%}"
    ax.text(j,i,txt,ha="center",va="center",fontsize=13,color="white" if not np.isnan(val) and val>.07 else "#233B50",fontweight="bold" if not np.isnan(val) else "normal")
ax.set_xticks(np.arange(-.5,4,1),minor=True)
ax.set_yticks(np.arange(-.5,len(months),1),minor=True)
ax.grid(which="minor",color="white",linewidth=2);ax.tick_params(which="minor",bottom=False,left=False)
for s in ax.spines.values():s.set_visible(False)
fig.text(.06,.09,"—  Not yet observable by 28 Feb 2021   |   0.00%  Observed month with no repeat purchasers",fontsize=10,color="#526B7D")
fig.text(.06,.05,"Month 0 is acquisition (100% by definition). September has partial observation coverage.",fontsize=10,color="#526B7D")
fig.savefig(p/"Cohort_Retention_Heatmap.png",dpi=170,bbox_inches="tight",facecolor="white")
plt.close(fig)
