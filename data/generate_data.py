"""Datos FICTICIOS: contactos comerciales de 'Servicios Demo', un negocio de servicios inventado. Sin relación con empresas o clientes reales.
Cada fila es un contacto: canal de entrada, tiempo de primera respuesta, etapas alcanzadas, resultado y motivo de pérdida. Semilla fija."""
import numpy as np, pandas as pd
rng=np.random.default_rng(21)
N=9000
chs={"WhatsApp (anuncios)":0.38,"Instagram DM":0.18,"Formulario web":0.16,"Google (llamada)":0.12,"Referido":0.10,"Facebook Messenger":0.06}
base_close={"WhatsApp (anuncios)":0.10,"Instagram DM":0.07,"Formulario web":0.16,"Google (llamada)":0.21,"Referido":0.33,"Facebook Messenger":0.06}
agents=["Ana","Bruno","Camila","Diego"]; agent_skill={"Ana":1.15,"Bruno":0.9,"Camila":1.05,"Diego":0.8}
start=pd.Timestamp("2025-01-01"); rows=[]
for i in range(N):
    ts=start+pd.Timedelta(minutes=int(rng.integers(0,365*24*60)))
    ch=rng.choice(list(chs),p=list(chs.values()))
    off=(ts.hour<8 or ts.hour>=19) or ts.weekday()==6
    # tiempo de primera respuesta (min): lento fuera de horario y en canales de mensajería
    mu={"WhatsApp (anuncios)":35,"Instagram DM":70,"Formulario web":55,"Google (llamada)":5,"Referido":20,"Facebook Messenger":90}[ch]
    rt=rng.lognormal(np.log(mu),0.9)*(6 if off else 1)
    rt=float(min(rt,2880)); ag=rng.choice(agents)
    resp_factor=1.6 if rt<=15 else (1.0 if rt<=60 else (0.6 if rt<=240 else 0.3))
    p_book=min(0.9,base_close[ch]*3.2*resp_factor*agent_skill[ag]); contacted=rng.random()<(0.93 if rt<=240 else 0.78)
    booked=contacted and rng.random()<min(0.9,p_book*1.0)
    showed=booked and rng.random()<(0.72 if ch!="Referido" else 0.86)
    won=showed and rng.random()<0.52
    lost=None
    if not won:
        if not contacted: lost="Sin respuesta del contacto"
        elif not booked: lost=rng.choice(["Precio","Eligió a la competencia","Sin interés","Sin seguimiento"],p=[.28,.22,.2,.30] if rt>60 else [.35,.25,.3,.10])
        elif not showed: lost="No asistió a la cita"
        else: lost=rng.choice(["Precio","Eligió a la competencia","Sin interés"],p=[.5,.3,.2])
    value=round(float(rng.normal(420,90)),2) if won else 0.0
    rows.append((f"L{i+1:05d}",ts,ch,ag,round(rt,1),bool(off),contacted,booked,showed,won,lost,value))
df=pd.DataFrame(rows,columns=["lead_id","created_at","channel","agent","first_response_min","after_hours","contacted","appointment_booked","attended","won","lost_reason","revenue"])
df.to_csv("data/leads.csv",index=False); print(len(df),"contactos | ganados",int(df.won.sum()),"| conv",round(df.won.mean()*100,1),"%")
