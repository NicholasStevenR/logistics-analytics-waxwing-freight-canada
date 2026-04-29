"""
waxwing_project2_analytics.py
Logistics Analytics Portfolio -- Shipment Volume & On-Time Delivery
Employer: Waxwing Freight Canada
Author: Nicholas Steven | nicholassteven@dal.ca | github.com/nicholasstevenr
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
SEED=1433; BASE_VOL=420; SLOPE=2.6; BASE_OTD=94.3
LGREY="#F5F5F5"; NAVY="#1B3A5C"; AMBER="#FF8F00"
rng=np.random.default_rng(SEED); months=np.arange(1,25)
vol=BASE_VOL+SLOPE*months+rng.normal(0,12,24)
vol=np.clip(vol.astype(int),BASE_VOL-20,BASE_VOL+70+int(SLOPE*25))
otd=BASE_OTD+rng.normal(0,1.2,24); otd=np.clip(otd,88.0,99.5)
fig,ax1=plt.subplots(figsize=(11.5,4),facecolor=LGREY); ax1.set_facecolor(LGREY)
ax1.bar(months,vol,color=NAVY,alpha=0.75,label="Shipment Volume")
ax2=ax1.twinx(); ax2.plot(months,otd,color=AMBER,lw=2.2,marker="o",ms=4,label="OTD %")
ax1.set_xlabel("Month"); ax1.set_ylabel("Shipments",color=NAVY)
ax2.set_ylabel("OTD %",color=AMBER); ax2.set_ylim(85,101)
ax1.set_xticks(months); ax1.tick_params(axis="x",labelsize=7)
fig.legend(loc="upper left",bbox_to_anchor=(0.07,0.93),fontsize=8,framealpha=0.85)
ax1.set_title("Shipment Volume & On-Time Delivery -- 24 Months",color=NAVY,fontsize=12,fontweight="bold")
fig.savefig("waxwing_project2_chart.png",dpi=150,bbox_inches="tight",facecolor=LGREY); plt.close(fig)
print(f"Peak volume: {np.max(vol)} (Month {np.argmax(vol)+1})")
print(f"Peak OTD: {np.max(otd):.2f}% | OTD dip: {np.min(otd):.2f}%")
print("Chart saved: waxwing_project2_chart.png")
