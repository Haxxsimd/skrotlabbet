---
id: cb-overvakning
namn: Övervakning av CB-stationen med Arduino
status: ide
behover:
  - tagg: mcu
  - tagg: komponent/motstand
    notering: spänningsdelare 100k/22k → ~27 V mätområde
  - tagg: komponent/kopplingsdack
  - tagg: aktuator/vibration
    notering: larm vid låg batterispänning
  - tagg: radio/cb-27mhz
    notering: EXT SP → likriktning → analogingång loggar kanalaktivitet
  - tagg: telefon/android
    notering: Xcover 4s via USB OTG + Termux laddar upp loggar
---

Bygger vidare på [cb-station](cb-station.md). Arduinon mäter batteri- och panelspänning och loggar
när kanalen är aktiv.
