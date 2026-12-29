"""Dashboard v2 (diseño ejecutivo). Datos FICTICIOS (negocio de servicios inventado). Ejecutar desde la raíz del repo."""
import json, sys, pandas as pd, numpy as np; sys.path.insert(0,"dashboard"); from style import *
k=json.load(open("analysis/kpis.json")); b=pd.read_csv("analysis/response_band.csv"); ch=pd.read_csv("analysis/channel_summary.csv").sort_values("pct_venta")
fig,bg=new()
header(bg,"04 · Customer Journey & Conversion Reporting","Responder en 15 minutos convierte más de 10 veces más que tardar más de 4 horas",
 "Negocio de servicios (ficticio) · 9.000 contactos, 2025 · datos sintéticos, ver README")
kpis(bg,[("Contactos",f"{k['contactos']:,}".replace(",","."),f"{k['contactados']/k['contactos']*100:.0f}% fue contactado",BLUE),("Conversión a venta",f"{k['conv']*100:.1f}%",f"{k['ganados']} ventas · ticket \\${k['ticket']:.0f}",TEAL),
 ("Primera respuesta (mediana)",f"{k['resp_mediana']:.0f} min",f"{k['pct_resp_gt1h']*100:.0f}% espera más de 1 hora",RED),("Contactos fuera de horario",f"{k['pct_after_hours']*100:.0f}%",f"respuesta mediana {k['resp_after']:.0f} min vs {k['resp_in']:.0f} min",AMB)])
ax=panel(fig,bg,60,370,1060,530,"Conversión según la velocidad de primera respuesta (%)","Cuanto más tarda la respuesta, menos ventas",pad=(34,86,30,70))
x=np.arange(len(b)); ax.bar(x,b.pct_venta*100,color=[TEAL,BLUE,AMB,RED],width=.58)
for i,v in enumerate(b.pct_venta*100): ax.text(i,v+.7,f"{v:.1f}%".replace(".",","),ha="center",color=TXT,fontsize=16,fontweight="bold")
ax.set_xticks(x); ax.set_xticklabels([f"{r}\nn = {n:,}".replace(",",".") for r,n in zip(b.rt_band,b.contactos)]); ax.set_ylim(0,35); ax.set_yticks([]); ax.tick_params(labelsize=12.5,colors=TXT)
note(ax,(3,b.pct_venta.iloc[3]*100+2),(2.1,26),f"{k['pct_resp_gt1h']*100:.0f}% de los contactos espera más de 1 h",RED)
ax=panel(fig,bg,1144,370,716,530,"Conversión por canal de entrada (%)","Volumen de contactos en gris; el canal más grande no es el mejor",pad=(190,86,120,34))
ax.barh(ch.channel,ch.pct_venta*100,color=[TEAL if v>.2 else (AMB if v>.06 else RED) for v in ch.pct_venta],height=.58)
for i,(v,n) in enumerate(zip(ch.pct_venta,ch.contactos)): ax.text(v*100+.6,i,f"{v*100:.1f}%".replace(".",","),va="center",color=TXT,fontsize=12.5,fontweight="bold"); ax.text(46,i,f"{n:,}".replace(",","."),va="center",ha="right",color=DIM,fontsize=11.5)
ax.set_xlim(0,48); ax.set_xticks([]); ax.tick_params(labelsize=12,colors=TXT)
strip(bg,"Qué haría","1) Meta de primera respuesta ≤ 15 min, con respuesta automática y cobertura fuera de horario.   2) Medir costo por venta, no por contacto.")
footer(bg,"Datos sintéticos (data/generate_data.py, semilla fija). La relación respuesta–conversión es una asociación; validar con un experimento antes de asumir causalidad.")
fig.savefig("dashboard/conversion_dashboard.png",dpi=100,facecolor=BG)
