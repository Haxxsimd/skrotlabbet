<!-- GENERERAD av verktyg/oversikt.py – redigera inte för hand -->

# Översikt

41 prylar · 9 projekt

## Projekt

### Övervakning av CB-stationen med Arduino – 6/6
*idé* · [öppna](projekt/cb-overvakning.md)

- ✅ `mcu` ← [Kjell Playknowlogy Uno](prylar/playknowlogy-uno.md) (okand)
- ✅ `komponent/motstand` ← [Playknowlogy Electronics Kit 233 delar](prylar/playknowlogy-elektronikkit.md) (okand) – spänningsdelare 100k/22k → ~27 V mätområde
- ✅ `komponent/kopplingsdack` ← [Playknowlogy Electronics Kit 233 delar](prylar/playknowlogy-elektronikkit.md) (okand)
- ✅ `aktuator/vibration` ← vibrationsmotor ur [Samsung E1100 skärmmodul med summer och vibrator](prylar/samsung-e1100-skarmmodul.md) (okand) – larm vid låg batterispänning
- ✅ `radio/cb-27mhz` ← [Retevis MB63 CB-radio](prylar/retevis-mb63.md) (okand) – EXT SP → likriktning → analogingång loggar kanalaktivitet
- ✅ `telefon/android` ← [Samsung Galaxy (trolig S21 Ultra – bekräfta)](prylar/samsung-s21-ultra-trolig.md) (sovrum), [Samsung Galaxy Xcover 4s (SM-G398FN/DS)](prylar/xcover-4s.md) (okand), [Telefon, okänd modell (tre kameror i avlång ö, droppnotch)](prylar/telefon-okand-trippelkamera.md) (sovrum) – Xcover 4s via USB OTG + Termux laddar upp loggar

### Bygg ihop ThinkPad E330 – 7/9
*idé* · [öppna](projekt/e330-ombygge.md)

- ✅ `laptopdel/e330-moderkort` ← [ThinkPad Edge E330 moderkort](prylar/thinkpad-e330-moderkort.md) (okand)
- ✅ `laptopdel/e330-skarm` ← [ThinkPad E330 – skärm, tangentbord, chassi, laddare](prylar/thinkpad-e330-ovrigt.md) (okand)
- ✅ `laptopdel/e330-tangentbord` ← [ThinkPad E330 – skärm, tangentbord, chassi, laddare](prylar/thinkpad-e330-ovrigt.md) (okand)
- ✅ `laptopdel/e330-chassi` ← [ThinkPad E330 – skärm, tangentbord, chassi, laddare](prylar/thinkpad-e330-ovrigt.md) (okand)
- ✅ `strom/laptopladdare-lenovo-20v` ← [ThinkPad E330 – skärm, tangentbord, chassi, laddare](prylar/thinkpad-e330-ovrigt.md) (okand)
- ❌ `cpu/rpga988b` → köp – i3/i5-3xxxM, ca 50–100 kr på Tradera
- ❌ `minne/ddr3-sodimm` → köp – DDR3/DDR3L – DDR4 passar inte
- ✅ `lagring/sata-ssd` ← [Crucial M500 480 GB (2,5" SATA SSD)](prylar/crucial-m500-480gb.md) (E01), [Kingston SSDNow 128 GB (2,5" SATA)](prylar/kingston-ssdnow-128gb.md) (okand)
- ✅ `natverk/wifi-minipcie` ← Intel mini-PCIe ur [Wi-Fi-kort ur laptops (2× mini-PCIe, 1× M.2)](prylar/wifi-kort-laptop.md) (E01), Lenovo/Realtek halv mini-PCIe ur [Wi-Fi-kort ur laptops (2× mini-PCIe, 1× M.2)](prylar/wifi-kort-laptop.md) (E01) – halv mini-PCIe, Lenovo-märkt (BIOS-vitlista)

### Hemmaserver av delarna i låda E01 – 6/8
*idé* · [öppna](projekt/b75-hemmaserver.md)

- ✅ `pc/moderkort-lga1155` ← [MSI B75MA-P45 (MS-7798) med CPU](prylar/msi-b75ma-p45.md) (E01)
- ✅ `cpu/lga1155` ← processor (modell okänd) ur [MSI B75MA-P45 (MS-7798) med CPU](prylar/msi-b75ma-p45.md) (E01) – läs modellen – i5/i7 med VT-d är bäst för Proxmox
- ✅ `minne/ddr3-dimm` ×2 ← [Corsair Dominator DDR3 (DIMM)](prylar/corsair-dominator-ddr3.md) ×2 (E01) – Dominator kan vara 1,65 V – kolla
- ✅ `kylning/cpu-intel-115x` ← [Intel boxkylare E97378-001 (LGA115x)](prylar/intel-boxkylare.md) (E01)
- ✅ `lagring/sata-ssd` ← [Crucial M500 480 GB (2,5" SATA SSD)](prylar/crucial-m500-480gb.md) (E01), [Kingston SSDNow 128 GB (2,5" SATA)](prylar/kingston-ssdnow-128gb.md) (okand) – systemdisk
- ✅ `lagring/hdd-35` ← [WD Green 1 TB (3,5" SATA, WD10EZRX)](prylar/wd-green-1tb.md) (E01) – backupdisk
- ❌ `strom/atx-nataggregat` → köp
- ❌ `pc/chassi` → köp – eller bygg en öppen bänk/hylla

### Bärbar lödstation av skrot – 2/3
*idé* · [öppna](projekt/lodstation.md)

- ✅ `kylning/flakt-120` ← [Corsair 120 mm-fläktar ×3 (gula fästen)](prylar/corsair-flaktar-120.md) ×3 (E01) – lödröksutsug – mät 12 V-drift innan montering
- ❌ `strom/12v` → köp – 12 V DC-adapter till fläkten, kolla lådorna först – läs strömmen på fläktens etikett
- ✅ `pc/flaktstyrning` ← [Fläktkontroller för frontpanel (SAN SHING)](prylar/flaktkontroller-san-shing.md) (E01) – valfritt, för tyst läge – ta reda på vilken kontakt som är ingång först

### Hållare för frontpanelerna i huvuddatorn – 2/4
*idé* · [öppna](projekt/frontpanel-hallare.md)

- ✅ `pc/frontpanel-usb` ← [PC-frontpanel med 4×USB och FireWire (SAN SHING BD8023-01C-G)](prylar/frontpanel-usb-1394.md) (huvuddator)
- ✅ `pc/frontpanel-ljud` ← [PC-frontpanel med eSATA och ljud (SAN SHING)](prylar/frontpanel-ljud-esata.md) (huvuddator)
- ❌ `mek/hallare` → bygg – 3D-print, aluminiumvinkel eller böjd plåt i ett tomt 5,25"-fack
- ❌ `mek/skruvar` → köp

### LTE-reservlina för homelabbet – 1/2
*idé* · [öppna](projekt/lte-reserv.md)

- ✅ `natverk/lte-usb` ← [Huawei E3276 LTE-USB-modem](prylar/huawei-e3276.md) (E01)
- ❌ `natverk/data-sim` → köp – billigt data-SIM (kontantkort) räcker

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
- `natverk/data-sim` → köp – LTE-reservlina för homelabbet
- `pc/chassi` → köp – Hemmaserver av delarna i låda E01
- `strom/12v` → köp – Bärbar lödstation av skrot
- `strom/atx-nataggregat` → köp – Hemmaserver av delarna i låda E01
- `verktyg/lodstation` → köp – Felsök HP-laptopen med bränd krets
- `verktyg/multimeter` → köp – Felsök HP-laptopen med bränd krets
- `verktyg/swr-meter` → köp – Solcellsdriven CB-station

## Prylar per låda

| Låda | Pryl | Skick | Beslut | Ger |
|---|---|---|---|---|
| E01 | [Analog övervakningskamera (PAL), öppnad](prylar/cctv-kamera-pal.md) | okänt | sälj | `kamera/analog-pal` |
| E01 | [ASUS laptopladdare](prylar/asus-laptopladdare.md) | okänt | behåll | `strom/laptopladdare-asus` |
| E01 | [ASUS M5A97 R2.0 (AM3+)](prylar/asus-m5a97-r2.md) | okänt | sälj | `pc/moderkort-am3plus` |
| E01 | [Blandat i låda E01](prylar/e01-blandat.md) | okänt | behåll | delar: Bluetooth-modul, liten DC-motor, USB-minne, aluminium-USB-hub |
| E01 | [Corsair 120 mm-fläktar ×3 (gula fästen)](prylar/corsair-flaktar-120.md) | okänt | behåll | `kylning/flakt-120` |
| E01 | [Corsair Dominator DDR3 (DIMM)](prylar/corsair-dominator-ddr3.md) | okänt | behåll | `minne/ddr3-dimm` |
| E01 | [Crucial M500 480 GB (2,5" SATA SSD)](prylar/crucial-m500-480gb.md) | okänt | behåll | `lagring/sata-ssd` |
| E01 | [Fläktkontroller för frontpanel (SAN SHING)](prylar/flaktkontroller-san-shing.md) | okänt | behåll | `pc/flaktstyrning` |
| E01 | [GP Supercell 9 V-batteri + 9 V-klips med DC-plugg](prylar/9v-batteri-dc-klips.md) | okänt | behåll | `batteri/9v` |
| E01 | [Huawei E3276 LTE-USB-modem](prylar/huawei-e3276.md) | okänt | behåll | `natverk/lte-usb` |
| E01 | [Huawei mobil Wi-Fi-router (E5-serien), isärplockad](prylar/huawei-mifi-demonterad.md) | för delar | behåll | `natverk/mifi` |
| E01 | [Intel boxkylare E97378-001 (LGA115x)](prylar/intel-boxkylare.md) | okänt | behåll | `kylning/cpu-intel-115x` |
| E01 | [Molex-förgrening](prylar/molex-splitter.md) | fungerar | behåll | `pc/molex-splitter` |
| E01 | [MSI B75MA-P45 (MS-7798) med CPU](prylar/msi-b75ma-p45.md) | okänt | behåll | `pc/moderkort-lga1155` · delar: processor (modell okänd) |
| E01 | [Noctua NF-B9 1600 (92 mm)](prylar/noctua-nf-b9.md) | okänt | behåll | `kylning/flakt-92` |
| E01 | [Sapphire Radeon HD 6950](prylar/sapphire-hd6950.md) | okänt | sälj | `pc/grafikkort-pcie` |
| E01 | [Små högtalarelement ×3 (bilhögtalartyp)](prylar/bilhogtalare-element.md) | okänt | behåll | `ljud/hogtalare-element` |
| E01 | [Tornkylare (okänd modell)](prylar/tornkylare-okand.md) | okänt | behåll | `kylning/cpu-tornkylare` |
| E01 | [WD Green 1 TB (3,5" SATA, WD10EZRX)](prylar/wd-green-1tb.md) | okänt | behåll | `lagring/hdd-35` |
| E01 | [Wi-Fi-kort ur laptops (2× mini-PCIe, 1× M.2)](prylar/wifi-kort-laptop.md) | okänt | plocka delar | delar: Intel mini-PCIe, Lenovo/Realtek halv mini-PCIe, Intel M.2 |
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
| sovrum | [Samsung Galaxy (trolig S21 Ultra – bekräfta)](prylar/samsung-s21-ultra-trolig.md) | trasig | sälj | `telefon/android` |
| sovrum | [Samsung Galaxy (trolig S7 edge – bekräfta), böjd ram](prylar/samsung-s7-edge-trolig.md) | trasig | släng |  |
| sovrum | [Telefon, okänd modell (tre kameror i avlång ö, droppnotch)](prylar/telefon-okand-trippelkamera.md) | trasig | behåll | `telefon/android` |

## Oanvända prylar

Sparade prylar som inget aktivt projekt har nytta av – kandidater att sälja, skänka eller hitta ett projekt till.

- [ASUS laptopladdare](prylar/asus-laptopladdare.md) (E01) – behåll
- [Blandat i låda E01](prylar/e01-blandat.md) (E01) – behåll
- [DDR4 SO-DIMM, 32 GB totalt](prylar/ddr4-sodimm-32gb.md) (okand) – behåll
- [GP Supercell 9 V-batteri + 9 V-klips med DC-plugg](prylar/9v-batteri-dc-klips.md) (E01) – behåll
- [Huawei mobil Wi-Fi-router (E5-serien), isärplockad](prylar/huawei-mifi-demonterad.md) (E01) – behåll
- [Molex-förgrening](prylar/molex-splitter.md) (E01) – behåll
- [Noctua NF-B9 1600 (92 mm)](prylar/noctua-nf-b9.md) (E01) – behåll
- [Samsung GT-E1100 moderkort](prylar/samsung-e1100-moderkort.md) (okand) – plocka delar
- [Samsung-batteri AB463446BU (800 mAh)](prylar/batteri-ab463446bu.md) (okand) – behåll
- [Samsung-batteri EB-BG390BBE (2800 mAh)](prylar/batteri-eb-bg390bbe.md) (okand) – behåll
- [Små högtalarelement ×3 (bilhögtalartyp)](prylar/bilhogtalare-element.md) (E01) – behåll
- [Tornkylare (okänd modell)](prylar/tornkylare-okand.md) (E01) – behåll
