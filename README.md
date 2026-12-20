# Skrotlabbet

Mitt "PCPartPicker för elektronikskrot": vad jag har, var det ligger, vad det kan användas till,
vad som kan byggas nu och vad som saknas.

👉 **[OVERSIKT.md](OVERSIKT.md)** – projekt med har/saknas, inköpslista, prylar per låda och
oanvända prylar. Genereras automatiskt; redigera aldrig för hand.

Homelab och datorer i drift dokumenteras i mitt separata homelab-repo.

## Så funkar det

- **`prylar/`** – en fil per sak. Front matter säger låda, skick, beslut och vad den **ger**
  (taggar). Under `delar:` listas det som går att plocka ur den.
- **`projekt/`** – en fil per idé. `behover:` listar taggar. Behovet `mcu` uppfylls av alla
  `mcu/...`-taggar, men `strom/12v` matchar inte `strom/12v-batteri`.
- **`taggar.yaml`** – ordlistan. Alla taggar måste finnas här, annars stoppar scriptet med fel.
- **`bilder/<id>/`** – foton per pryl.
- **`mallar/`** – kopiera när du lägger till något för hand.

Fältvärden: `skick` = fungerar · okant · trasig · delar. `beslut` = behall · plocka · salj · slang · salt.
`status` = ide · pagar · parkerad · klar. Prylar med `slang`/`salt` räknas aldrig som tillgängliga.
`reserverad: <projekt-id>` viker en pryl för ett projekt så att andra projekt inte räknar med den.

## Lägga till prylar

1. Fota (översikt + närbild på etiketter). Google Lens för snabb ID.
2. Lägg bilderna i Drive-mappen `skrotlabbet/inkorg`, eller skicka dem till Claude i chatten.
3. Claude identifierar, skriver `prylar/<id>.md` och lägger bilderna i `bilder/<id>/`.
4. Pusha – GitHub Action uppdaterar `OVERSIKT.md`.

En session per låda håller nere kostnaden.

## Kommandon

```bash
pip install -r requirements.txt
python3 verktyg/oversikt.py              # skriv OVERSIKT.md
python3 verktyg/oversikt.py --kontroll   # är OVERSIKT.md aktuell?
python3 -m pytest -q                     # tester
```

Repot är privat: bilder kan visa IMEI- och serienummer.
