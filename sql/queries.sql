-- Tabla: leads (data/leads.csv)
-- 1. Embudo
SELECT COUNT(*) AS contactos, SUM(contacted) AS contactados, SUM(appointment_booked) AS citas, SUM(attended) AS asistieron, SUM(won) AS ganados FROM leads;
-- 2. Conversión por tramo de tiempo de primera respuesta
SELECT CASE WHEN first_response_min<=15 THEN '1. <=15 min' WHEN first_response_min<=60 THEN '2. 15-60 min' WHEN first_response_min<=240 THEN '3. 1-4 h' ELSE '4. >4 h' END AS tramo,
       COUNT(*) AS contactos, ROUND(100.0*AVG(appointment_booked),1) AS pct_cita, ROUND(100.0*AVG(won),1) AS pct_venta
FROM leads GROUP BY 1 ORDER BY 1;
-- 3. Canal
SELECT channel, COUNT(*) AS contactos, ROUND(100.0*AVG(won),1) AS pct_venta, ROUND(SUM(revenue),0) AS ingresos FROM leads GROUP BY channel ORDER BY pct_venta DESC;
-- 4. Horario
SELECT after_hours, COUNT(*) AS contactos, ROUND(100.0*AVG(won),1) AS pct_venta FROM leads GROUP BY after_hours;
-- 5. Motivos de pérdida
SELECT lost_reason, COUNT(*) AS n FROM leads WHERE won=0 GROUP BY 1 ORDER BY n DESC;
