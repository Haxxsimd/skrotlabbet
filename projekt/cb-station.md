---
id: cb-station
namn: Solcellsdriven CB-station
status: ide
behover:
  - tagg: radio/cb-27mhz
  - tagg: sol/panel
  - tagg: sol/laddregulator
  - tagg: batteri/12v
    notering: AGM 7–20 Ah, eller LiFePO4 om regulatorn har läget
  - tagg: el/sakring
    notering: nära batteriets pluspol
  - tagg: el/kabel-12v
  - tagg: antenn/27mhz
    annars: bygg
    notering: kvartsvåg ~2,62 m + 3–4 radialer, eller dipol ~2,6 m/ben
  - tagg: kontakt/pl259
    notering: hane till radions SO-239
  - tagg: verktyg/swr-meter
    notering: NanoVNA ~400–600 kr är bästa lärverktyget
---

Solpanel → laddregulator → 12 V-batteri → MB63. Mät in antennen till SWR under 2.
Använd batteri (inte switchat nätaggregat) när du lyssnar – mindre brus på 27 MHz.
