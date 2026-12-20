<!-- GENERERAD av verktyg/oversikt.py – redigera inte för hand -->

# Översikt

18 prylar · 6 projekt

## Projekt

### Övervakning av CB-stationen med Arduino – 6/6
*idé* · [öppna](projekt/cb-overvakning.md)

- ✅ `mcu` ← [Kjell Playknowlogy Uno](prylar/playknowlogy-uno.md) (okand)
- ✅ `komponent/motstand` ← [Playknowlogy Electronics Kit 233 delar](prylar/playknowlogy-elektronikkit.md) (okand) – spänningsdelare 100k/22k → ~27 V mätområde
- ✅ `komponent/kopplingsdack` ← [Playknowlogy Electronics Kit 233 delar](prylar/playknowlogy-elektronikkit.md) (okand)
- ✅ `aktuator/vibration` ← vibrationsmotor ur [Samsung E1100 skärmmodul med summer och vibrator](prylar/samsung-e1100-skarmmodul.md) (okand) – larm vid låg batterispänning
- ✅ `radio/cb-27mhz` ← [Retevis MB63 CB-radio](prylar/retevis-mb63.md) (okand) – EXT SP → likriktning → analogingång loggar kanalaktivitet
- ✅ `telefon/android` ← [Samsung Galaxy Xcover 4s (SM-G398FN/DS)](prylar/xcover-4s.md) (okand) – Xcover 4s via USB OTG + Termux laddar upp loggar

### Bygg ihop ThinkPad E330 – 6/8
*idé* · [öppna](projekt/e330-ombygge.md)

- ✅ `laptopdel/e330-moderkort` ← [ThinkPad Edge E330 moderkort](prylar/thinkpad-e330-moderkort.md) (okand)
- ✅ `laptopdel/e330-skarm` ← [ThinkPad E330 – skärm, tangentbord, chassi, laddare](prylar/thinkpad-e330-ovrigt.md) (okand)
- ✅ `laptopdel/e330-tangentbord` ← [ThinkPad E330 – skärm, tangentbord, chassi, laddare](prylar/thinkpad-e330-ovrigt.md) (okand)
- ✅ `laptopdel/e330-chassi` ← [ThinkPad E330 – skärm, tangentbord, chassi, laddare](prylar/thinkpad-e330-ovrigt.md) (okand)
- ✅ `strom/laptopladdare-lenovo-20v` ← [ThinkPad E330 – skärm, tangentbord, chassi, laddare](prylar/thinkpad-e330-ovrigt.md) (okand)
- ❌ `cpu/rpga988b` → köp – i3/i5-3xxxM, ca 50–100 kr på Tradera
- ❌ `minne/ddr3-sodimm` → köp – DDR3/DDR3L – DDR4 passar inte
- ✅ `lagring/sata-ssd` ← [Kingston SSDNow 128 GB (2,5" SATA)](prylar/kingston-ssdnow-128gb.md) (okand)

### Hållare för frontpanelerna i huvuddatorn – 2/4
*idé* · [öppna](projekt/frontpanel-hallare.md)

- ✅ `pc/frontpanel-usb` ← [PC-frontpanel med 4×USB och FireWire (SAN SHING BD8023-01C-G)](prylar/frontpanel-usb-1394.md) (huvuddator)
- ✅ `pc/frontpanel-ljud` ← [PC-frontpanel med eSATA och ljud (SAN SHING)](prylar/frontpanel-ljud-esata.md) (huvuddator)
- ❌ `mek/hallare` → bygg – 3D-print, aluminiumvinkel eller böjd plåt i ett tomt 5,25"-fack
- ❌ `mek/skruvar` → köp

### Ny CPU-fläkt till laptopen – 1/2
*idé* · [öppna](projekt/flaktlaptop.md)

- ✅ `dator/laptop-flaktlos` ← [Laptop som saknar CPU-fläkt (modell okänd, 8 GB DDR4)](prylar/laptop-utan-flakt.md) (okand)
- ❌ `kylning/laptopflakt` → köp – kräver modellnummer → reservdelsnummer

### Felsök HP-laptopen med bränd krets – 1/3
*idé* · [öppna](projekt/hp-felsokning.md)

- ✅ `dator/laptop-hp-trasig` ← [HP-laptop med bränd krets (modell okänd)](prylar/hp-laptop-trasig.md) (okand)
- ❌ `verktyg/multimeter` → köp
- ❌ `verktyg/lodstation` → köp

### Solcellsdriven CB-station – 3/9
*idé* · [öppna](projekt/cb-station.md)

- ✅ `radio/cb-27mhz` ← [Retevis MB63 CB-radio](prylar/retevis-mb63.md) (okand)
- ✅ `sol/panel` ← [Solpanel (effekt okänd)](prylar/solpanel.md) (okand)
- ✅ `sol/laddregulator` ← [Solartronics solcellsladdregulator](prylar/solartronics-laddregulator.md) (okand)
- ❌ `batteri/12v` → köp – AGM 7–20 Ah, eller LiFePO4 om regulatorn har läget
- ❌ `el/sakring` → köp – nära batteriets pluspol
- ❌ `el/kabel-12v` → köp
- ❌ `antenn/27mhz` → bygg – kvartsvåg ~2,62 m + 3–4 radialer, eller dipol ~2,6 m/ben
- ❌ `kontakt/pl259` → köp – hane till radions SO-239
- ❌ `verktyg/swr-meter` → köp – NanoVNA ~400–600 kr är bästa lärverktyget

## Inköpslista

- `antenn/27mhz` → bygg – Solcellsdriven CB-station
- `batteri/12v` → köp – Solcellsdriven CB-station
- `cpu/rpga988b` → köp – Bygg ihop ThinkPad E330
- `el/kabel-12v` → köp – Solcellsdriven CB-station
- `el/sakring` → köp – Solcellsdriven CB-station
- `kontakt/pl259` → köp – Solcellsdriven CB-station
- `kylning/laptopflakt` → köp – Ny CPU-fläkt till laptopen
- `mek/hallare` → bygg – Hållare för frontpanelerna i huvuddatorn
- `mek/skruvar` → köp – Hållare för frontpanelerna i huvuddatorn
- `minne/ddr3-sodimm` → köp – Bygg ihop ThinkPad E330
- `verktyg/lodstation` → köp – Felsök HP-laptopen med bränd krets
- `verktyg/multimeter` → köp – Felsök HP-laptopen med bränd krets
- `verktyg/swr-meter` → köp – Solcellsdriven CB-station

## Prylar per låda

| Låda | Pryl | Skick | Beslut | Ger |
|---|---|---|---|---|
| huvuddator | [PC-frontpanel med 4×USB och FireWire (SAN SHING BD8023-01C-G)](prylar/frontpanel-usb-1394.md) | fungerar | behåll | `pc/frontpanel-usb`, `kontakt/usb-a`, `kontakt/usb-header-9pin` |
| huvuddator | [PC-frontpanel med eSATA och ljud (SAN SHING)](prylar/frontpanel-ljud-esata.md) | fungerar | behåll | `pc/frontpanel-ljud`, `pc/frontpanel-esata`, `kontakt/ljud-35mm`, `kontakt/esata` |
| okand | [DDR4 SO-DIMM, 32 GB totalt](prylar/ddr4-sodimm-32gb.md) | okänt | behåll | `minne/ddr4-sodimm` |
| okand | [HP-laptop med bränd krets (modell okänd)](prylar/hp-laptop-trasig.md) | trasig | behåll | `dator/laptop-hp-trasig` |
| okand | [Kingston SSDNow 128 GB (2,5" SATA)](prylar/kingston-ssdnow-128gb.md) | okänt | behåll | `lagring/sata-ssd` |
| okand | [Kjell Playknowlogy Uno](prylar/playknowlogy-uno.md) | okänt | behåll | `mcu/arduino-uno` |
| okand | [Laptop som saknar CPU-fläkt (modell okänd, 8 GB DDR4)](prylar/laptop-utan-flakt.md) | trasig | behåll | `dator/laptop-flaktlos` |
| okand | [Playknowlogy Electronics Kit 233 delar](prylar/playknowlogy-elektronikkit.md) | fungerar | behåll | `komponent/kopplingsdack`, `komponent/motstand`, `komponent/potentiometer`, `komponent/lysdiod`, `komponent/knapp`, `komponent/kopplingskablar`, `komponent/kopplingsdack-natdel` |
| okand | [Retevis MB63 CB-radio](prylar/retevis-mb63.md) | fungerar | behåll | `radio/cb-27mhz`, `kontakt/so239` |
| okand | [Samsung E1100 skärmmodul med summer och vibrator](prylar/samsung-e1100-skarmmodul.md) | okänt | plocka delar | delar: vibrationsmotor, högtalare/summer |
| okand | [Samsung Galaxy Xcover 4s (SM-G398FN/DS)](prylar/xcover-4s.md) | okänt | behåll | `telefon/android` |
| okand | [Samsung GT-E1100 moderkort](prylar/samsung-e1100-moderkort.md) | okänt | plocka delar | delar: SIM-hållare |
| okand | [Samsung-batteri AB463446BU (800 mAh)](prylar/batteri-ab463446bu.md) | okänt | behåll | `batteri/li-ion-1s` |
| okand | [Samsung-batteri EB-BG390BBE (2800 mAh)](prylar/batteri-eb-bg390bbe.md) | okänt | behåll | `batteri/li-ion-1s` |
| okand | [Solartronics solcellsladdregulator](prylar/solartronics-laddregulator.md) | okänt | behåll | `sol/laddregulator`, `strom/5v-usb` |
| okand | [Solpanel (effekt okänd)](prylar/solpanel.md) | okänt | behåll | `sol/panel` |
| okand | [ThinkPad E330 – skärm, tangentbord, chassi, laddare](prylar/thinkpad-e330-ovrigt.md) | okänt | behåll | `laptopdel/e330-skarm`, `laptopdel/e330-tangentbord`, `laptopdel/e330-chassi`, `strom/laptopladdare-lenovo-20v` |
| okand | [ThinkPad Edge E330 moderkort](prylar/thinkpad-e330-moderkort.md) | okänt | behåll | `laptopdel/e330-moderkort` |

## Oanvända prylar

Sparade prylar som inget aktivt projekt har nytta av – kandidater att sälja, skänka eller hitta ett projekt till.

- [DDR4 SO-DIMM, 32 GB totalt](prylar/ddr4-sodimm-32gb.md) (okand) – behåll
- [Samsung GT-E1100 moderkort](prylar/samsung-e1100-moderkort.md) (okand) – plocka delar
- [Samsung-batteri AB463446BU (800 mAh)](prylar/batteri-ab463446bu.md) (okand) – behåll
- [Samsung-batteri EB-BG390BBE (2800 mAh)](prylar/batteri-eb-bg390bbe.md) (okand) – behåll
