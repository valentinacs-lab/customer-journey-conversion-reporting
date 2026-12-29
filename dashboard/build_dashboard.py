"""Genera dashboard/conversion_dashboard.png. Datos FICTICIOS."""
import json, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
for f in fm.findSystemFonts():
    if "Inter-" in f or "Inter[" in f: fm.fontManager.addfont(f)
plt.rcParams["font.family"]="Inter"
BG,CARD,TXT,MUT="#0B1220","#131C2E","#E8EEF9","#8FA0BD"; BLUE,TEAL,AMB,RED="#4F9DFF","#2DD4BF","#FBBF24","#FB7185"
k=json.load(open("analysis/kpis.json")); band=pd.read_csv("analysis/response_band.csv"); ch=pd.read_csv("analysis/channel_summary.csv")
fig=plt.figure(figsize=(19.2,12),facecolor=BG)
def card(x,y,w,h,pad=None,title=None):
    bg=fig.add_axes([x,y,w,h]); bg.set_facecolor(CARD); bg.set_xticks([]); bg.set_yticks([]); [s.set_visible(False) for s in bg.spines.values()]
    if pad is None: return bg
    if title: fig.text(x+.012,y+h-.028,title,fontsize=14,color=TXT,fontweight="bold",va="center")
    l,b,r,t=pad; ax=fig.add_axes([x+w*l,y+h*b,w*(r-l),h*(t-b)]); ax.set_facecolor("none"); [s.set_visible(False) for s in ax.spines.values()]; return ax
fig.text(.03,.955,"Customer Journey & Conversion Reporting",fontsize=30,fontweight="bold",color=TXT)
fig.text(.03,.925,"Negocio de servicios ficticio  ·  9.000 contactos, 2025  ·  datos sintéticos, ver README",fontsize=13,color=MUT)
s=fig.add_axes([.03,.845,.94,.065]); s.set_facecolor("#1B2740"); s.set_xticks([]); s.set_yticks([]); [x.set_visible(False) for x in s.spines.values()]
s.text(.01,.62,"EXECUTIVE SUMMARY",fontsize=10,color=AMB,fontweight="bold",va="center")
s.text(.01,.25,f"Se convierte el {k['conv']*100:.1f}% de los contactos, pero la velocidad de respuesta separa las ventas: {k['conv_le15']*100:.0f}% si se responde en ≤15 min vs {k['conv_gt4h']*100:.1f}% si tarda más de 4 h. El {k['pct_resp_gt1h']*100:.0f}% de los contactos espera más de 1 hora.",fontsize=13.5,color=TXT,va="center")
kp=[("Contactos",f"{k['contactos']:,}","año 2025",BLUE),("Conversión a venta",f"{k['conv']*100:.1f}%",f"{k['ganados']} ventas",TEAL),("Resp. mediana",f"{k['resp_mediana']:.0f} min",f"{k['pct_resp_gt1h']*100:.0f}% espera >1 h",RED),
    ("Fuera de horario",f"{k['pct_after_hours']*100:.0f}%",f"resp. mediana {k['resp_after']:.0f} min",AMB),("Ticket promedio",f"${k['ticket']:.0f}","ingresos \\$"+f"{k['ingresos']/1e3:.0f}K",BLUE),("Cita → venta",f"{k['ganados']/k['asistieron']*100:.0f}%",f"asistencia {k['asistieron']/k['citas']*100:.0f}%",TEAL)]
for i,(t,v,dd,c) in enumerate(kp):
    ax=card(.03+i*.158,.735,.148,.095)
    ax.text(.07,.78,t.upper(),fontsize=9.5,color=MUT,fontweight="bold",transform=ax.transAxes); ax.text(.07,.36,v.replace("$","\\$") if not v.startswith("\\") else v,fontsize=26,color=TXT,fontweight="bold",transform=ax.transAxes); ax.text(.07,.11,dd,fontsize=11,color=c,transform=ax.transAxes)
# Embudo
ax=card(.03,.37,.3,.33,pad=(.30,.06,.9,.82),title="Embudo del contacto a la venta")
st=["Contactos","Contactados","Cita agendada","Asistió","Venta"]; vals=[k["contactos"],k["contactados"],k["citas"],k["asistieron"],k["ganados"]]
ax.barh(st[::-1],vals[::-1],color=[TEAL,BLUE,BLUE,BLUE,BLUE],height=.62)
for i,v in enumerate(vals[::-1]): ax.text(v+150,i,f"{v:,}  ({v/vals[0]*100:.0f}%)",va="center",color=TXT,fontsize=11)
ax.set_xlim(0,13000); ax.set_xticks([]); ax.tick_params(colors=TXT,length=0,labelsize=11.5)
# Respuesta vs conversion
ax=card(.345,.37,.31,.33,pad=(.12,.14,.95,.8),title="Conversión según velocidad de primera respuesta")
cols=[TEAL,BLUE,AMB,RED]; ax.bar([f"{b}\nn={n:,}" for b,n in zip(band.rt_band,band.contactos)],band.pct_venta*100,color=cols,width=.62)
for i,(v,n) in enumerate(zip(band.pct_venta,band.contactos)): ax.text(i,v*100+.7,f"{v*100:.1f}%",ha="center",color=TXT,fontsize=14,fontweight="bold"); pass
ax.set_ylim(0,32); ax.set_yticks([]); ax.tick_params(colors=TXT,length=0,labelsize=11.5)
# Canal
ax=card(.67,.37,.30,.33,pad=(.30,.06,.95,.82),title="Conversión por canal de entrada")
c=ch.sort_values("pct_venta"); ax.barh(c.channel,c.pct_venta*100,color=[TEAL if v>.2 else (AMB if v>.06 else RED) for v in c.pct_venta],height=.6)
for i,(v,n) in enumerate(zip(c.pct_venta,c.contactos)): ax.text(v*100+.5,i,f"{v*100:.1f}%  ·  {n:,}",va="center",color=TXT,fontsize=10.5)
ax.set_xlim(0,42); ax.set_xticks([]); ax.tick_params(colors=TXT,length=0,labelsize=10.5)
def panel(x,w,title,color,items):
    ax=card(x,.04,w,.3); ax.text(.04,.9,title,fontsize=13,color=color,fontweight="bold",transform=ax.transAxes)
    for i,t in enumerate(items): ax.text(.04,.72-i*.24,t.replace("$","\\$"),fontsize=12,color=TXT,va="top",transform=ax.transAxes,linespacing=1.45)
panel(.03,.305,"ALERTAS",RED,[f"{k['pct_resp_gt1h']*100:.0f}% de los contactos espera más de 1 h;\nconversión de {band.pct_venta.iloc[3]*100:.1f}% si pasan 4 h.",f"Fuera de horario ({k['pct_after_hours']*100:.0f}% del volumen):\nrespuesta mediana {k['resp_after']:.0f} min vs {k['resp_in']:.0f} min.","WhatsApp de anuncios: 38% del volumen y\nsolo 7,2% de conversión."])
panel(.345,.305,"INSIGHTS",BLUE,["Referidos y llamadas de Google convierten\n25–28%; son canales de intención alta.","Mensajería (Instagram, Messenger) convierte\n<4%: se responde tarde y con menor intención.","Los agentes rinden parecido (9,5–12,1%):\nel cuello de botella es el proceso, no la persona."])
panel(.66,.31,"RECOMENDACIONES",TEAL,["1. Meta de primera respuesta ≤15 min con\n    respuesta automática y cobertura fuera de horario.","2. Priorizar leads por canal e intención;\n    medir costo por venta, no por contacto.","3. Escenario ilustrativo: llevar los contactos lentos\n    a la tasa de 15–60 min = ~"+f"{k['extra_sales']:.0f} ventas más."])
fig.text(.03,.012,"Nota: la relación respuesta–conversión es asociación; en los datos sintéticos también influyen canal y horario. Validar con una prueba antes de asumir causalidad.",fontsize=10,color=MUT)
fig.savefig("dashboard/conversion_dashboard.png",dpi=100,facecolor=BG)
