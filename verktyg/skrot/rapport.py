"""Renderar OVERSIKT.md från inlästa data och matchningsresultat."""
from __future__ import annotations

from .ladda import Data, Pryl
from .matcha import BehovStatus, Kalla, ProjektStatus, oanvanda

GENERERAD = "<!-- GENERERAD av verktyg/oversikt.py – redigera inte för hand -->"

SKICK = {"fungerar": "fungerar", "okant": "okänt", "trasig": "trasig", "delar": "för delar"}
BESLUT = {"behall": "behåll", "plocka": "plocka delar", "salj": "sälj", "slang": "släng",
          "salt": "såld"}
STATUS = {"ide": "idé", "pagar": "pågår", "parkerad": "parkerad", "klar": "klar"}
ANNARS = {"kop": "köp", "bygg": "bygg"}
STATUS_ORDNING = {"pagar": 0, "ide": 0, "parkerad": 1, "klar": 2}


def _lank(p: Pryl) -> str:
    return f"[{p.namn}](prylar/{p.fil.name})"


def _kalla(k: Kalla) -> str:
    text = f"{k.del_namn} ur {_lank(k.pryl)}" if k.del_namn else _lank(k.pryl)
    if not k.del_namn and k.pryl.antal > 1:
        text += f" ×{k.pryl.antal}"
    text += f" ({k.pryl.lada})"
    if k.reserverad_for:
        text += f" *reserverad för {k.reserverad_for}*"
    return text


def _behovsrad(bs: BehovStatus) -> str:
    b = bs.behov
    tagg = f"`{b.tagg}`" + (f" ×{b.antal}" if b.antal > 1 else "")
    if bs.uppfyllt:
        rad = f"- ✅ {tagg} ← " + ", ".join(_kalla(k) for k in bs.kallor)
    else:
        rad = f"- ❌ {tagg} → {ANNARS[b.annars]}"
        if bs.kallor:
            rad += " (finns men räcker inte: " + ", ".join(_kalla(k) for k in bs.kallor) + ")"
    if b.notering:
        rad += f" – {b.notering}"
    return rad


def _sortera(statusar: list[ProjektStatus]) -> list[ProjektStatus]:
    def nyckel(s: ProjektStatus):
        andel = s.klara / s.totalt if s.totalt else 0
        return (STATUS_ORDNING[s.projekt.status], -andel, s.projekt.namn.lower())

    return sorted(statusar, key=nyckel)


def rendera(data: Data, statusar: list[ProjektStatus]) -> str:
    ut = [GENERERAD, "", "# Översikt", ""]
    ut.append(f"{len(data.prylar)} prylar · {len(data.projekt)} projekt")
    ut.append("")

    ut += ["## Projekt", ""]
    if not statusar:
        ut += ["*Inga projekt ännu.*", ""]
    for s in _sortera(statusar):
        p = s.projekt
        ut.append(f"### {p.namn} – {s.klara}/{s.totalt}")
        ut.append(f"*{STATUS[p.status]}* · [öppna](projekt/{p.fil.name})")
        ut.append("")
        ut += [_behovsrad(bs) for bs in s.behov]
        ut.append("")

    ut += ["## Inköpslista", ""]
    saknas: dict[tuple[str, str], list[str]] = {}
    for s in _sortera(statusar):
        if s.projekt.status in ("klar", "parkerad"):
            continue
        for bs in s.behov:
            if not bs.uppfyllt:
                saknas.setdefault((bs.behov.tagg, bs.behov.annars), []).append(s.projekt.namn)
    if not saknas:
        ut.append("*Inget saknas för aktiva projekt.*")
    for (tagg, annars), projekt in sorted(saknas.items()):
        ut.append(f"- `{tagg}` → {ANNARS[annars]} – {', '.join(projekt)}")
    ut.append("")

    ut += ["## Prylar per låda", ""]
    if data.prylar:
        ut += ["| Låda | Pryl | Skick | Beslut | Ger |", "|---|---|---|---|---|"]
        for p in sorted(data.prylar, key=lambda p: (p.lada.lower(), p.namn.lower())):
            ger = ", ".join(f"`{t}`" for t in p.ger)
            if p.delar:
                ger += (" · " if ger else "") + "delar: " + ", ".join(d.namn for d in p.delar)
            ut.append(f"| {p.lada} | {_lank(p)} | {SKICK[p.skick]} | {BESLUT[p.beslut]} | {ger} |")
    else:
        ut.append("*Inga prylar ännu.*")
    ut.append("")

    ut += ["## Oanvända prylar", "",
           "Sparade prylar som inget aktivt projekt har nytta av – kandidater att sälja, "
           "skänka eller hitta ett projekt till.", ""]
    lista = oanvanda(data, statusar)
    if not lista:
        ut.append("*Alla sparade prylar används.*")
    for p in lista:
        ut.append(f"- {_lank(p)} ({p.lada}) – {BESLUT[p.beslut]}")
    ut.append("")
    return "\n".join(ut)
