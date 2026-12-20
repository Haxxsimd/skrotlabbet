"""Läser in prylar, projekt och taggordlistan och validerar dem."""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

import yaml

TAGG_RE = re.compile(r"^[a-z0-9-]+(/[a-z0-9-]+)*$")
ID_RE = re.compile(r"^[a-z0-9-]+$")
SKICK = {"fungerar", "okant", "trasig", "delar"}
BESLUT = {"behall", "plocka", "salj", "slang", "salt"}
STATUS = {"ide", "pagar", "parkerad", "klar"}
ANNARS = {"kop", "bygg"}


@dataclass
class Del:
    namn: str
    ger: list[str]


@dataclass
class Pryl:
    id: str
    namn: str
    typ: str
    lada: str
    skick: str
    beslut: str
    antal: int
    ger: list[str]
    delar: list[Del]
    reserverad: str | None
    fil: Path


@dataclass
class Behov:
    tagg: str
    antal: int = 1
    notering: str = ""
    annars: str = "kop"


@dataclass
class Projekt:
    id: str
    namn: str
    status: str
    behover: list[Behov]
    fil: Path


@dataclass
class Data:
    prylar: list[Pryl] = field(default_factory=list)
    projekt: list[Projekt] = field(default_factory=list)
    taggar: set[str] = field(default_factory=set)


class Valideringsfel(Exception):
    def __init__(self, fel: list[str]):
        self.fel = fel
        super().__init__("\n".join(fel))


def _las_front_matter(fil: Path) -> dict:
    text = fil.read_text(encoding="utf-8")
    rader = text.splitlines()
    if not rader or rader[0].strip() != "---":
        raise ValueError("saknar front matter (filen ska börja med ---)")
    try:
        slut = next(i for i in range(1, len(rader)) if rader[i].strip() == "---")
    except StopIteration:
        raise ValueError("front matter avslutas inte med ---") from None
    try:
        innehall = yaml.safe_load("\n".join(rader[1:slut]))
    except yaml.YAMLError as e:
        raise ValueError(f"trasig YAML: {e}") from None
    if not isinstance(innehall, dict):
        raise ValueError("front matter är inte en mappning")
    return innehall


def _las_taggar(rot: Path) -> set[str]:
    fil = rot / "taggar.yaml"
    if not fil.exists():
        raise Valideringsfel(["taggar.yaml saknas"])
    try:
        innehall = yaml.safe_load(fil.read_text(encoding="utf-8")) or {}
    except yaml.YAMLError as e:
        raise Valideringsfel([f"taggar.yaml: trasig YAML: {e}"]) from None
    if not isinstance(innehall, dict):
        raise Valideringsfel(["taggar.yaml: ska vara en mappning 'kategori: [namn, ...]'"])
    taggar: set[str] = set()
    fel: list[str] = []
    for kategori, namn in innehall.items():
        if namn is None:
            namn = []
        if not isinstance(namn, list):
            fel.append(f"taggar.yaml: '{kategori}' ska ha en lista, t.ex. {kategori}: [{namn}]")
            continue
        for t in [str(kategori)] + [f"{kategori}/{n}" for n in namn]:
            if not TAGG_RE.match(t):
                fel.append(f"taggar.yaml: taggen '{t}' har fel format (a-z, 0-9, -)")
            taggar.add(t)
    if fel:
        raise Valideringsfel(fel)
    return taggar


class _Granskare:
    """Samlar fel för en fil och hämtar fält med typkontroll."""

    def __init__(self, rel: str, d: dict, fel: list[str]):
        self.rel, self.d, self.fel = rel, d, fel
        self.ok = True

    def logga(self, msg: str) -> None:
        self.fel.append(f"{self.rel}: {msg}")
        self.ok = False

    def text(self, falt: str, standard: str | None = None) -> str:
        v = self.d.get(falt, standard)
        if v is None:
            self.logga(f"fältet '{falt}' saknas")
            return ""
        return str(v)

    def val(self, falt: str, tillatna: set[str], standard: str | None = None) -> str:
        v = self.text(falt, standard)
        if v and v not in tillatna:
            self.logga(f"'{falt}: {v}' är inte giltigt (tillåtna: {', '.join(sorted(tillatna))})")
        return v

    def lista(self, falt: str) -> list:
        v = self.d.get(falt)
        if v is None:
            return []
        if not isinstance(v, list):
            self.logga(f"'{falt}' ska vara en lista (rader som börjar med -), fick {v!r}")
            return []
        return v

    def heltal(self, falt: str, standard: int) -> int:
        v = self.d.get(falt, standard)
        if not isinstance(v, int) or isinstance(v, bool) or v < 1:
            self.logga(f"'{falt}' ska vara ett heltal ≥ 1, fick {v!r}")
            return standard
        return v

    def taggar(self, varden, taggar: set[str], var: str) -> list[str]:
        if varden is None:
            return []
        if not isinstance(varden, list):
            self.logga(f"'{var}' ska vara en lista")
            return []
        ut = []
        for t in varden:
            t = str(t)
            if not TAGG_RE.match(t):
                self.logga(f"taggen '{t}' i {var} har fel format (a-z, 0-9, -, /)")
            elif t not in taggar:
                self.logga(f"taggen '{t}' i {var} finns inte i taggar.yaml")
            ut.append(t)
        return ut


def _kolla_id(g: _Granskare, fil: Path) -> str:
    id_ = g.text("id")
    if id_ and id_ != fil.stem:
        g.logga(f"id '{id_}' matchar inte filnamnet '{fil.stem}'")
    elif id_ and not ID_RE.match(id_):
        g.logga(f"id '{id_}' får bara innehålla a-z, 0-9 och -")
    return id_


def _las_pryl(fil: Path, rel: str, d: dict, taggar: set[str], fel: list[str]) -> Pryl | None:
    g = _Granskare(rel, d, fel)
    id_ = _kolla_id(g, fil)
    delar = []
    for i, dl in enumerate(g.lista("delar")):
        if not isinstance(dl, dict) or "namn" not in dl:
            g.logga(f"delar[{i}] ska ha 'namn' och 'ger'")
            continue
        delar.append(Del(str(dl["namn"]), g.taggar(dl.get("ger"), taggar, f"delar[{i}].ger")))
    pryl = Pryl(
        id=id_,
        namn=g.text("namn"),
        typ=g.text("typ", "okand"),
        lada=g.text("lada", "okand"),
        skick=g.val("skick", SKICK, "okant"),
        beslut=g.val("beslut", BESLUT),
        antal=g.heltal("antal", 1),
        ger=g.taggar(d.get("ger"), taggar, "ger"),
        delar=delar,
        reserverad=str(d["reserverad"]) if d.get("reserverad") else None,
        fil=fil,
    )
    return pryl if g.ok else None


def _las_projekt(fil: Path, rel: str, d: dict, taggar: set[str], fel: list[str]) -> Projekt | None:
    g = _Granskare(rel, d, fel)
    id_ = _kolla_id(g, fil)
    behover = []
    for i, b in enumerate(g.lista("behover")):
        if not isinstance(b, dict) or "tagg" not in b:
            g.logga(f"behover[{i}] ska ha 'tagg'")
            continue
        bg = _Granskare(f"{rel} behover[{i}]", b, fel)
        tagg = bg.taggar([b["tagg"]], taggar, "tagg")[0]
        behov = Behov(
            tagg=tagg,
            antal=bg.heltal("antal", 1),
            notering=str(b.get("notering") or ""),
            annars=bg.val("annars", ANNARS, "kop"),
        )
        if not bg.ok:
            g.ok = False
        behover.append(behov)
    projekt = Projekt(id=id_, namn=g.text("namn"), status=g.val("status", STATUS, "ide"),
                      behover=behover, fil=fil)
    return projekt if g.ok else None


def ladda(rot: Path) -> Data:
    rot = Path(rot)
    taggar = _las_taggar(rot)
    fel: list[str] = []
    data = Data(taggar=taggar)

    for mapp, lasare, lista in (
        ("prylar", _las_pryl, data.prylar),
        ("projekt", _las_projekt, data.projekt),
    ):
        sedda: dict[str, str] = {}
        for fil in sorted((rot / mapp).glob("*.md")):
            rel = f"{mapp}/{fil.name}"
            try:
                d = _las_front_matter(fil)
            except ValueError as e:
                fel.append(f"{rel}: {e}")
                continue
            obj = lasare(fil, rel, d, taggar, fel)
            if obj is None:
                continue
            if obj.id in sedda:
                fel.append(f"{rel}: id '{obj.id}' används redan i {sedda[obj.id]}")
                continue
            sedda[obj.id] = rel
            lista.append(obj)

    projekt_id = {p.id for p in data.projekt}
    for p in data.prylar:
        if p.reserverad and p.reserverad not in projekt_id:
            fel.append(f"prylar/{p.fil.name}: reserverad för okänt projekt '{p.reserverad}'")

    if fel:
        raise Valideringsfel(fel)
    return data
