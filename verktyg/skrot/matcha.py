"""Matchar projektens behov mot vad prylarna (och deras delar) ger."""
from __future__ import annotations

from dataclasses import dataclass

from .ladda import Behov, Data, Projekt, Pryl

EJ_TILLGANGLIG = {"slang", "salt"}
SPARAS = {"behall", "plocka"}


@dataclass
class Kalla:
    pryl: Pryl
    del_namn: str | None = None
    reserverad_for: str | None = None


@dataclass
class BehovStatus:
    behov: Behov
    kallor: list[Kalla]
    uppfyllt: bool


@dataclass
class ProjektStatus:
    projekt: Projekt
    behov: list[BehovStatus]
    klara: int
    totalt: int


def uppfyller(tagg: str, behov: str) -> bool:
    """Taggen uppfyller behovet om den är behovet eller ligger under det i hierarkin."""
    return tagg == behov or tagg.startswith(behov + "/")


def _kallor(data: Data, projekt: Projekt, behov: str) -> list[Kalla]:
    hela, delar = [], []
    for p in sorted(data.prylar, key=lambda p: p.namn.lower()):
        if p.beslut in EJ_TILLGANGLIG:
            continue
        annat = p.reserverad if p.reserverad and p.reserverad != projekt.id else None
        if any(uppfyller(t, behov) for t in p.ger):
            hela.append(Kalla(p, None, annat))
        for d in p.delar:
            if any(uppfyller(t, behov) for t in d.ger):
                delar.append(Kalla(p, d.namn, annat))

    def ordning(k: Kalla) -> int:
        if k.pryl.reserverad == projekt.id:
            return 0
        return 2 if k.reserverad_for else 1

    return sorted(hela, key=ordning) + sorted(delar, key=ordning)


def _tillgangligt(kallor: list[Kalla]) -> int:
    return sum(
        (1 if k.del_namn else k.pryl.antal) for k in kallor if not k.reserverad_for
    )


def matcha(data: Data) -> list[ProjektStatus]:
    ut = []
    for projekt in data.projekt:
        statusar = []
        for b in projekt.behover:
            kallor = _kallor(data, projekt, b.tagg)
            statusar.append(BehovStatus(b, kallor, _tillgangligt(kallor) >= b.antal))
        ut.append(ProjektStatus(projekt, statusar, sum(s.uppfyllt for s in statusar), len(statusar)))
    return ut


def oanvanda(data: Data, statusar: list[ProjektStatus]) -> list[Pryl]:
    """Sparade, ej reserverade prylar som inget aktivt (ej klart) projekt har nytta av."""
    anvanda = {
        k.pryl.id
        for s in statusar
        if s.projekt.status != "klar"
        for bs in s.behov
        for k in bs.kallor
    }
    return sorted(
        (p for p in data.prylar
         if p.beslut in SPARAS and p.id not in anvanda and not p.reserverad),
        key=lambda p: p.namn.lower(),
    )
