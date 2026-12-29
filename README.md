# 04 · Customer Journey & Conversion Reporting

> **Datos ficticios.** Negocio de servicios inventado; 9.000 contactos sintéticos generados con `data/generate_data.py` (semilla fija). No corresponde a ninguna empresa ni cliente real.

![Dashboard](dashboard/conversion_dashboard.png)

## Problema de negocio
Un negocio recibe contactos por WhatsApp, redes, web, llamadas y referidos. Se mide cuántos llegan, pero no **dónde se pierden en el recorrido** ni cuánto pesa el tiempo de respuesta. Pregunta: *¿qué parte del embudo y qué canal explican las ventas perdidas?*

## Datos (`data/leads.csv`)
Un registro por contacto: canal de entrada, agente, fecha, tiempo de primera respuesta (min), fuera de horario, contactado, cita agendada, asistencia, venta, motivo de pérdida e ingreso. Origen sintético con patrones incluidos a propósito (la conversión cae con la demora, los referidos y las llamadas convierten más).

## Metodología
Python (pandas) y SQL (SQLite) con verificación cruzada (`analysis/analysis.py`, `sql/queries.sql`): embudo por etapa, conversión por tramo de respuesta, canal, horario y agente, y motivos de pérdida. Escenario ilustrativo de impacto.

## Hallazgos
1. **La velocidad separa las ventas:** 27,5% de conversión si se responde en ≤15 min vs 2,6% si tarda más de 4 h; 65% de los contactos espera más de 1 h.
2. **El 61% de los contactos llega fuera de horario** y se responde en 222 min (mediana) vs 36 min en horario; convierten 8,8% vs 13,6%.
3. **Los canales de mayor volumen no son los mejores:** WhatsApp de anuncios aporta 38% del volumen y convierte 7,2%; referidos y llamadas de Google convierten 25–28%.
4. Los agentes rinden parecido (9,5–12,1%): el cuello de botella es el proceso.

## Recomendaciones
Meta de primera respuesta ≤15 min con respuesta automática y cobertura fuera de horario; priorizar por canal e intención; medir costo por venta y no por contacto.

## Limitaciones
La relación respuesta–conversión es una **asociación**: canal y horario también influyen. El escenario de "~518 ventas más" es ilustrativo, no una predicción. Con datos reales se validaría con una prueba controlada.

## Reproducir
```bash
pip install -r requirements.txt
python data/generate_data.py && python analysis/analysis.py && python dashboard/build_dashboard.py
```
