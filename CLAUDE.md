# Skrotlabbet – instruktioner för Claude

Ägarens personliga inventarie över elektronik, delar och projektidéer. Allt skrivs på svenska.
Läs README.md för datamodellen.

## Lägga in en låda
1. Ägaren skickar bilder i chatten eller lägger dem i Drive-mappen `skrotlabbet` (HEIC går bra).
   Hämta dem, konvertera till JPEG (max 1200 px) och titta via kontaktark, 6 bilder per ark.
   En bild på en lapp med lådans etikett (t.ex. E01) gäller bilderna efter den.
   Ägaren flyttar inlästa bilder till `skrotlabbet/klart` i Drive.
   Titta på varje bild en gång; skriv sedan allt som text så att bilden inte behöver läsas igen.
2. Identifiera: tillverkare, modell, märkning, och vad det kan användas till. Läs etiketter
   ordagrant. **Gissa aldrig en modell** – skriv "okänd" i namnet och be om en närbild.
3. Skapa `prylar/<id>.md` från `mallar/pryl.md`. `id` = filnamnet, bara a-z, 0-9 och -.
   - `ger:` beskriver förmågor, inte modellen. Återanvänd taggar i `taggar.yaml`; lägg till en
     ny tagg där bara när ingen befintlig passar.
   - Saker som är värda att plocka ur läggs under `delar:`.
   - Föreslå `beslut` (behall/plocka/salj/slang) med en rad motivering i anteckningen.
   - Skriv inte ut IMEI- eller serienummer i texten.
4. Lägg bilder i `bilder/<id>/01.jpg`, `02.jpg`… och länka dem i anteckningen.
5. Om prylen öppnar ett nytt projekt: skapa `projekt/<id>.md` från `mallar/projekt.md`.
6. Kör `python3 verktyg/oversikt.py` och `python3 -m pytest -q`. Rätta alla fel scriptet skriver.
7. Committa prylar, bilder och `OVERSIKT.md` tillsammans.

## Säkerhet att alltid nämna kort
Svullna eller djupurladdade Li-ion-celler, säkring nära 12 V-batteriers pluspol, urladdning av
kondensatorer i nätdrivna apparater, CB-sändning utan antenn.
