# Skrotlabbet Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Ett privat git-repo där prylar och projekt är textfiler och ett script genererar `OVERSIKT.md` med "har / saknas", inköpslista och oanvända prylar.

**Architecture:** Markdown-filer med YAML-front matter i `prylar/` och `projekt/`, en ordlista `taggar.yaml`. Ett Python-paket `verktyg/skrot/` laddar och validerar, matchar behov mot förmågor och renderar markdown. En GitHub Action kör det vid push.

**Tech Stack:** Python 3.10+, PyYAML, pytest, GitHub Actions.

**Spec:** `docs/superpowers/specs/2026-12-20-skrotlabbet-design.md`

## Global Constraints
- Allt innehåll och alla fältnamn på svenska; fältnamn och taggar utan å/ä/ö (ASCII), fritext får ha å/ä/ö.
- Tagg-format: `^[a-z0-9-]+(/[a-z0-9-]+)*$`. Alla taggar måste finnas i `taggar.yaml`.
- Behov `x` uppfylls av tagg `x` eller `x/...` – aldrig av `x-något`.
- Prylar med `beslut: slang` eller `beslut: salt` räknas aldrig som tillgängliga.
- `OVERSIKT.md` är genererad och börjar med en rad som säger det.
- Endast beroenden: PyYAML (+ pytest för test).

## Datamodell (fältnamn som alla tasks använder)
Pryl (`prylar/<id>.md`): `id` (= filnamn), `namn`, `typ`, `lada`, `skick` (`fungerar|okant|trasig|delar`), `beslut` (`behall|plocka|salj|slang|salt`), `antal` (default 1), `ger: [tagg]`, `delar: [{namn, ger: [tagg]}]` (default []), `reserverad` (projekt-id, valfri).
Projekt (`projekt/<id>.md`): `id`, `namn`, `status` (`ide|pagar|parkerad|klar`), `behover: [{tagg, antal=1, notering="", annars: kop|bygg}]`.

## Review Focus
1. Trasig/saknad front matter eller okänt fält-värde (t.ex. `beslut: sälj`) → tydligt fel med filnamn, inte stacktrace. → Task 1 `test_ogiltigt_beslut_ger_fel_med_filnamn`.
2. Tagg som inte finns i ordlistan (stavfel) → fel med filnamn och taggen. → Task 1 `test_okand_tagg`.
3. Prefixfälla: behov `strom/12v` får inte matcha `strom/12v-batteri`. → Task 2 `test_prefix_kraver_snedstreck`.
4. Pryl reserverad för ett annat projekt får inte räknas som tillgänglig, men ska synas. → Task 2 `test_reserverad_for_annat_projekt`.
5. Samma id i två filer / id ≠ filnamn → fel. → Task 1 `test_dubbelt_id`.

---

### Task 1: Laddning och validering

**Files:**
- Create: `verktyg/skrot/__init__.py`, `verktyg/skrot/ladda.py`, `tests/test_ladda.py`, `tests/conftest.py`, `requirements.txt` (`PyYAML`, `pytest`)

**Interfaces:**
- Produces: dataclasses `Del(namn: str, ger: list[str])`, `Pryl(id, namn, typ, lada, skick, beslut, antal: int, ger: list[str], delar: list[Del], reserverad: str|None, fil: Path)`, `Behov(tagg: str, antal: int, notering: str, annars: str)`, `Projekt(id, namn, status, behover: list[Behov], fil: Path)`, `Data(prylar: list[Pryl], projekt: list[Projekt], taggar: set[str])`; `class Valideringsfel(Exception)` med `.fel: list[str]`; `ladda(rot: Path) -> Data`.
- `taggar.yaml` är en mappning `kategori: [namn, ...]` → taggarna blir `kategori` och `kategori/namn`.

- [ ] **Step 1: Write failing tests** i `tests/test_ladda.py` med en `skapa_repo(tmp_path, prylar={}, projekt={}, taggar=...)`-fixture i `conftest.py`:
  - `test_laddar_pryl_och_projekt`: en pryl med `ger: [mcu/arduino-uno]` och ett projekt med behov `mcu` → `ladda()` ger 1 pryl med `antal == 1`, `delar == []`, och 1 projekt med `behover[0].antal == 1`, `annars == "kop"`.
  - `test_ogiltigt_beslut_ger_fel_med_filnamn`: `beslut: sälj` → `Valideringsfel`, något element i `.fel` innehåller `"prylar/x.md"` och `"beslut"`.
  - `test_saknad_front_matter`: fil utan `---` → `Valideringsfel` med filnamnet.
  - `test_okand_tagg`: `ger: [mcu/esp32]` när ordlistan saknar den → fel innehåller `"mcu/esp32"`.
  - `test_dubbelt_id`: `id: a` i `a.md` och `b.md` → fel; även `id` ≠ filnamn → fel.
  - `test_tom_repo`: inga filer → `Data` med tomma listor.
  - `test_alla_fel_samlas`: två trasiga filer → `len(.fel) == 2`.
- [ ] **Step 2:** `pytest tests/test_ladda.py -v` → FAIL (modul saknas).
- [ ] **Step 3:** Implementera `ladda()`; front matter = text mellan första två `---`-rader, `yaml.safe_load`; samla alla fel och kasta ett `Valideringsfel` i slutet.
- [ ] **Step 4:** `pytest tests/test_ladda.py -v` → PASS.
- [ ] **Step 5:** Commit `Lägg till laddning och validering`.

### Task 2: Matchning

**Files:** Create `verktyg/skrot/matcha.py`, `tests/test_matcha.py`

**Interfaces:**
- Consumes: `Data`, `Pryl`, `Projekt`, `Behov` från Task 1.
- Produces: `Kalla(pryl: Pryl, del_namn: str|None, reserverad_for: str|None)`; `BehovStatus(behov: Behov, kallor: list[Kalla], uppfyllt: bool)`; `ProjektStatus(projekt: Projekt, behov: list[BehovStatus], klara: int, totalt: int)`; `uppfyller(tagg: str, behov: str) -> bool`; `matcha(data: Data) -> list[ProjektStatus]`; `oanvanda(data: Data, statusar: list[ProjektStatus]) -> list[Pryl]`.

- [ ] **Step 1: Write failing tests:**
  - `test_prefix_kraver_snedstreck`: `uppfyller("mcu/arduino-uno","mcu")` True; `uppfyller("mcu","mcu")` True; `uppfyller("strom/12v-batteri","strom/12v")` False.
  - `test_slang_och_salt_raknas_inte`: enda källan har `beslut: salt` → `uppfyllt is False`, `kallor == []`.
  - `test_delar_raknas_med_delnamn`: pryl `e1100` med `delar: [{namn: vibrationsmotor, ger: [aktuator/vibration]}]` → källa med `del_namn == "vibrationsmotor"`, uppfyllt.
  - `test_antal`: behov `antal: 2`, en pryl `antal: 1` → ej uppfyllt; `antal: 2` → uppfyllt.
  - `test_reserverad_for_annat_projekt`: pryl `reserverad: b`, projekt `a` behöver den → källan finns med `reserverad_for == "b"`, `uppfyllt is False`; i projekt `b` uppfyllt.
  - `test_klara_och_totalt`: 3 behov varav 2 uppfyllda → `klara == 2, totalt == 3`.
  - `test_oanvanda`: pryl med `beslut: behall` vars taggar inget aktivt projekt (status ≠ `klar`) behöver → med i `oanvanda`; pryl med `beslut: slang` → inte med.
- [ ] **Step 2:** `pytest tests/test_matcha.py -v` → FAIL.
- [ ] **Step 3:** Implementera. Hela prylar före delar i `kallor`; tillgängligt antal = summa `antal` för ej-reserverade-för-annat källor (delar räknas som 1).
- [ ] **Step 4:** `pytest -v` → PASS.
- [ ] **Step 5:** Commit `Lägg till matchning av behov mot förmågor`.

### Task 3: Rapport och kommandorad

**Files:** Create `verktyg/skrot/rapport.py`, `verktyg/oversikt.py`, `tests/test_rapport.py`

**Interfaces:**
- Consumes: `ladda`, `Valideringsfel`, `matcha`, `oanvanda`.
- Produces: `rendera(data: Data, statusar: list[ProjektStatus]) -> str`; CLI `python3 verktyg/oversikt.py [--rot PATH] [--kontroll]` skriver `OVERSIKT.md` i roten; `--kontroll` skriver inget och returnerar 1 om filen skulle ändras. Vid `Valideringsfel`: skriv varje fel på stderr, exit 2.

- [ ] **Step 1: Write failing tests:**
  - `test_rubrik_och_genererad_rad`: utdata börjar med `<!-- GENERERAD av verktyg/oversikt.py – redigera inte för hand -->` och innehåller `## Projekt`, `## Inköpslista`, `## Prylar per låda`, `## Oanvända prylar`.
  - `test_projektrad`: projekt "CB-station" 1/2 → raden `### CB-station – 1/2` finns; uppfyllt behov visas som `✅ \`tagg\` ← Namn (Lnn)`, delkälla som `← vibrationsmotor ur Namn (Lnn)`, saknat som `❌ \`tagg\` → köp` respektive `→ bygg`.
  - `test_sortering`: projekt med högst andel klara först; `status: klar` sist.
  - `test_inkopslista_summerar`: två projekt saknar samma tagg → en rad i inköpslistan som nämner båda projekten.
  - `test_cli_valideringsfel_exit_2` och `test_cli_kontroll`: via `subprocess`.
- [ ] **Step 2:** `pytest tests/test_rapport.py -v` → FAIL.
- [ ] **Step 3:** Implementera. Länka namn till filen (`[Namn](prylar/id.md)`). Prylar per låda som tabell: Låda | Pryl | Skick | Beslut, sorterad på låda, sedan namn.
- [ ] **Step 4:** `pytest -v` → PASS.
- [ ] **Step 5:** Commit `Lägg till rapport och kommandorad`.

### Task 4: Innehåll, mallar och instruktioner

**Files:** Create `taggar.yaml`, `mallar/pryl.md`, `mallar/projekt.md`, `prylar/*.md`, `projekt/*.md`, `bilder/.gitkeep`, `README.md`, `CLAUDE.md`, `OVERSIKT.md` (genererad), `.gitignore`

- [ ] **Step 1:** Skriv `taggar.yaml` med kategorierna `strom, batteri, laddning, mcu, radio, antenn, dator, minne, lagring, skarm, ljud, aktuator, kontakt, kylning, telefon, sol, verktyg`.
- [ ] **Step 2:** Lägg in prylarna från konversationen 2026-12-20 (12 från bilderna + E330-skärm/tangentbord/laddare, HP-laptop med bränd krets, laptop utan CPU-fläkt med 8 GB DDR4, 32 GB DDR4 SO-DIMM, frontpaneler i huvudchassit). Okänt låda = `okand`. Okänd modell skrivs i anteckningen, inte gissad.
- [ ] **Step 3:** Lägg in projekten `cb-station`, `e330-ombygge`, `hp-felsokning`, `frontpanel-hallare`, `flaktlaptop`.
- [ ] **Step 4:** README (vad, hur man lägger till, kommandon), CLAUDE.md (inmatningsflödet: bilder → identifiera → skapa pryl → kör scriptet; maskera inte men håll repot privat; en session per låda).
- [ ] **Step 5:** `python3 verktyg/oversikt.py` → exit 0, `OVERSIKT.md` skapad; granska att CB-station visar saknat batteri och antenn.
- [ ] **Step 6:** Commit `Lägg till ordlista, mallar och första inventariet`.

### Task 5: GitHub Action

**Files:** Create `.github/workflows/oversikt.yml`

- [ ] **Step 1:** Workflow på `push` till `main` och `pull_request`: setup-python 3.12, `pip install -r requirements.txt`, `pytest -q`, `python3 verktyg/oversikt.py`; på push till main: committa `OVERSIKT.md` om ändrad med meddelandet `Uppdatera OVERSIKT.md [skip ci]` (`permissions: contents: write`). På pull_request: `python3 verktyg/oversikt.py --kontroll`.
- [ ] **Step 2:** Validera YAML lokalt (`python3 -c "import yaml;yaml.safe_load(open(...))"`).
- [ ] **Step 3:** Commit `Lägg till GitHub Action för översikten`.
