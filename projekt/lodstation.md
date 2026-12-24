---
id: lodstation
namn: Bärbar lödstation av skrot
status: ide
behover:
  - tagg: kylning/flakt-120
    notering: lödröksutsug – mät 12 V-drift innan montering
  - tagg: strom/12v
    notering: 12 V DC-adapter till fläkten, kolla lådorna först – läs strömmen på fläktens etikett
  - tagg: pc/flaktstyrning
    notering: valfritt, för tyst läge – ta reda på vilken kontakt som är ingång först
---

En skiva med kolvhållare, tredje hand, lampa och röksug som går att lyfta undan från skrivbordet.
Ungefär en kväll. Skissen är inte skalenlig; måtten är inte tagna än.

![Skiss av lödstationen](../bilder/lodstation/01.png)

## Delar som finns men inte är inlagda som prylar

Identifierade från foton i chatten 2026-12-24.

| Nr | Del | Används till | Att kolla |
|---|---|---|---|
| 1 | COB-arbetslampa med krok, fungerar | Ljus från sidan | Bländning och skugga |
| 1 | Svart U-fäste i plåt | Stolpe för lampan | Mått |
| 2 | Vinkeljärn ×2 | Fäste för fläkten | Sitter på hyllan med NZXT-fläkten i dag |
| 3, 4 | Rulle med mörk metalltråd | Kolvhållare och armar | Magnettest, se nedan |
| 3 | Förzinkad plåt med Y-formad tunga | Värmeskydd under kolven | Okänt ursprung |
| 5 | Träskiva med svarta lister | Bas, listerna flyttas under som fötter | Mått, troligen MDF |
| 6 | Förkromad trådkorg | Tenn, flux och verktyg | – |

Finns enligt ägaren: lödkolvar, flux, skruv och verktyg. Saknas: förstoringsglas (börja utan).
Krokodilklämmor: osäkert, kontrollera.

## Byggordning

1. **Magnettest på tråden.** Fastnar magneten är det stål och tråden duger till kolvhållaren.
   Annars kan det vara lackad koppar: använd den bara till armarna.
2. **Bas.** Flytta listerna till undersidan. Skivan ska inte vicka.
3. **Provlägg allt** och mät innan något borras.
4. **Kolvhållare.** Linda en kon runt något lite bredare än kolvens metallrör och skruva fast den
   över plåten. Kolven ska ligga kvar när man stöter till skivan.
5. **Armar.** Tvinna 2–3 trådar, högst ca 15 cm, med krokodilklämmor och krympslang på käftarna.
   De ska hålla ett kretskort utan att sjunka.
6. **Lampa** ovanför och åt sidan, så att tennet inte bländar.
7. **Fläkt** 15–20 cm bakom arbetet, blåser bort från dig. Luften går normalt ut på sidan med stagen.

## Fläktens inkoppling

Vanlig ordning: 1 = GND, 2 = +12 V, 3 = tacho, 4 = PWM (om den finns). Kontrollera mot kontaktens styrning.
Förväntat: 11,4–12,6 V mellan stift 1 och 2, ström nära etikettens värde. Utan PWM-signal ska
fläkten gå på full fart.

- Använd inte ASUS-laddaren direkt: sådana ger oftast 19 V.
- [Fläktkontrollern](../prylar/flaktkontroller-san-shing.md): spåra JP1 och JP2 innan den spänningssätts.

## Kan gå fel

- Mjuk tråd sjunker under tunga kort: kortare arm eller en tråd till.
- Chassifläktar orkar inte dra genom tjockt kolfilter: tunt filter eller inget.
- Skruv drar sig i MDF: förborra eller använd genomgående bult.
- Listerna ser ut som skum eller gummi och tål inte kolven: håll dem på undersidan.
