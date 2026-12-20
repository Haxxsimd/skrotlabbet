# Skrotlabbet – design

## Varför
Ett personligt "PCPartPicker för elektronikskrot". Ägaren har många lådor med telefoner,
laptops, laddare, batterier, kretskort och delar men ingen överblick. Målet är att snabbt se
**vad som finns, var det ligger, vad det kan användas till, vad som kan byggas nu och vad som
saknas** – och därmed kunna bestämma behåll / plocka delar / sälj / släng.

## Mål
- Inventarie: en post per pryl med låda, skick, beslut, bilder och vad den *ger*.
- Projekt: en post per idé med vad den *behöver*.
- Automatisk översikt: per projekt "har / saknas" + samlad inköpslista + prylar som inte
  används av något projekt (sälj-/slängkandidater).
- Enkelt att mata in: bilder från mobilen → Claude identifierar → skriver posten.

## Icke-mål
- Ingen webbapp, databas eller server. Ingen publik delning (repot är privat).
- Ingen lokal LLM nu (X79-maskinen saknar AVX2; dåligt pris/prestanda för bildigenkänning).

## Anti-mål
- Att verktyget tar mer tid än mekandet. Allt ska gå att redigera som vanlig text, även från
  GitHub i mobilen.

## Begränsningar
- Privat repo på GitHub Free → ingen GitHub-wiki/Pages; markdown i repot renderas ändå.
- Bilder kan visa IMEI/serienummer → repot förblir privat.

## Angreppssätt (övervägda)
1. **Textfiler i git + script som genererar översikt (valt).** Billigt, hållbart, läsbart
   av allt (även en framtida lokal LLM eller InvenTree). Kräver disciplin i taggnamn → löses med
   en ordlista som scriptet validerar mot.
2. Färdigt lagerverktyg (InvenTree/Homebox på Proxmox). Bra lager, men ingen matchning mot
   projekt och mer drift.
3. Egen webbapp med databas. Mest flexibelt, men exakt den fälla anti-målet varnar för.

## Kärnidé: matcha på förmågor, inte modeller
- Prylar listar `ger:` – taggar som `strom/12v-batteri`, `mcu/arduino-uno`, `batteri/li-ion-1s`.
- Projekt listar `behover:` – taggar. Ett behov `mcu` uppfylls av alla taggar under `mcu/`
  (hierarki med `/`).
- Delar som kan plockas ur en pryl (`delar:`) räknas också, markerade "plocka ur X".
- Prylar med beslut `slang` eller `salt` räknas inte.
- Alla taggar måste finnas i `taggar.yaml`; okända taggar ger fel.

## Struktur
```
prylar/<id>.md      YAML-front matter + fria anteckningar
projekt/<id>.md     YAML-front matter + plan/anteckningar
bilder/<id>/        foton per pryl
taggar.yaml         ordlista över förmågor
verktyg/oversikt.py genererar OVERSIKT.md, validerar
OVERSIKT.md         genererad – redigeras inte för hand
mallar/             mallar för ny pryl / nytt projekt
CLAUDE.md           instruktioner för Claude-sessioner (inmatningsflöde)
```

## Inmatningsflöde
Fota med mobilen (Google Lens för snabb ID) → lägg bilder i Drive-mappen
`skrotlabbet/inkorg` eller skicka i chatten → Claude identifierar, skapar `prylar/<id>.md`,
lägger bilder i `bilder/<id>/` → översikten uppdateras. En session per låda.

## Generering
`python3 verktyg/oversikt.py` (Python 3 + PyYAML). En GitHub Action kör scriptet vid push och
committar `OVERSIKT.md`. Scriptet har tester (pytest).

## Lämnat åt byggaren
Exakta fältnamn, utseende på OVERSIKT.md, taggarnas startuppsättning.
