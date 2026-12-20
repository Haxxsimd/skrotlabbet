---
id: samsung-e1100-skarmmodul
namn: Samsung E1100 skärmmodul med summer och vibrator
typ: kretskort
lada: okand
skick: okant
beslut: plocka
delar:
  - {namn: vibrationsmotor, ger: [aktuator/vibration]}
  - {namn: högtalare/summer, ger: [ljud/hogtalare-liten]}
---

Liten färgskärm på kort med kontakt, plus högtalare och vibrationsmotor på kablar.
Skärmen är inte värd att driva (okänd styrkrets, inget datablad) – köp en 1,8" ST7735 i stället.
Vibrationsmotorn drivs från Arduino via transistor med diod över motorn.

![](../bilder/samsung-e1100-skarmmodul/01.jpg)
