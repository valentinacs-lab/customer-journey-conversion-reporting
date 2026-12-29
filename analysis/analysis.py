import pandas as pd, numpy as np, sqlite3, json
d=pd.read_csv("data/leads.csv",parse_dates=["created_at"])
for c in ["contacted","appointment_booked","attended","won","after_hours"]: d[c]=d[c].astype(int)
d["rt_band"]=pd.cut(d.first_response_min,[-1,15,60,240,1e9],labels=["≤15 min","15–60 min","1–4 h",">4 h"])
band=d.groupby("rt_band",observed=True).agg(contactos=("lead_id","count"),pct_cita=("appointment_booked","mean"),pct_venta=("won","mean")).reset_index()
ch=d.groupby("channel").agg(contactos=("lead_id","count"),pct_venta=("won","mean"),mediana_resp_min=("first_response_min","median"),ingresos=("revenue","sum")).reset_index().sort_values("pct_venta",ascending=False)
ah=d.groupby("after_hours").agg(contactos=("lead_id","count"),pct_venta=("won","mean"),mediana_resp_min=("first_response_min","median")).reset_index()
lost=d[d.won==0].lost_reason.value_counts().rename_axis("motivo").reset_index(name="n")
ag=d.groupby("agent").agg(contactos=("lead_id","count"),pct_venta=("won","mean"),mediana_resp_min=("first_response_min","median")).reset_index()
# ¿cuántas ventas se ganarían si los contactos con respuesta >1h se atendieran a la tasa del tramo 15–60 min? (escenario ilustrativo)
slow=band[band.rt_band.isin(["1–4 h",">4 h"])]; rate=band.loc[band.rt_band=="15–60 min","pct_venta"].iloc[0]
extra=float((slow.contactos*(rate-slow.pct_venta)).sum()); ticket=d.loc[d.won==1,"revenue"].mean()
f=[len(d),d.contacted.sum(),d.appointment_booked.sum(),d.attended.sum(),d.won.sum()]
k=dict(contactos=int(f[0]),contactados=int(f[1]),citas=int(f[2]),asistieron=int(f[3]),ganados=int(f[4]),conv=float(d.won.mean()),ingresos=float(d.revenue.sum()),ticket=float(ticket),
 resp_mediana=float(d.first_response_min.median()),pct_resp_gt1h=float((d.first_response_min>60).mean()),pct_after_hours=float(d.after_hours.mean()),
 conv_le15=float(band.pct_venta.iloc[0]),conv_gt4h=float(band.pct_venta.iloc[3]),conv_after=float(ah.pct_venta.iloc[1]),conv_in=float(ah.pct_venta.iloc[0]),
 resp_after=float(ah.mediana_resp_min.iloc[1]),resp_in=float(ah.mediana_resp_min.iloc[0]),extra_sales=extra,extra_rev=extra*ticket)
json.dump(k,open("analysis/kpis.json","w"),indent=1)
band.to_csv("analysis/response_band.csv",index=False); ch.to_csv("analysis/channel_summary.csv",index=False); lost.to_csv("analysis/lost_reasons.csv",index=False); ag.to_csv("analysis/agent_summary.csv",index=False); ah.to_csv("analysis/hours_summary.csv",index=False)
con=sqlite3.connect(":memory:"); d.drop(columns="rt_band").to_sql("leads",con,index=False)
s=pd.read_sql("SELECT COUNT(*) n, SUM(won) w FROM leads WHERE first_response_min<=15",con)
assert s.n[0]==band.contactos.iloc[0] and s.w[0]==round(band.pct_venta.iloc[0]*band.contactos.iloc[0])
print(json.dumps(k,indent=1)); print(band); print(ch); print(lost); print("OK SQL==pandas")
