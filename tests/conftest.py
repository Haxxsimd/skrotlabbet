import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "verktyg"))

STANDARD_TAGGAR = """\
mcu: [arduino-uno]
strom: [12v, 12v-batteri]
aktuator: [vibration]
radio: [cb-27mhz]
"""


def pryl_text(id, ger=("mcu/arduino-uno",), beslut="behall", lada="L01", **extra):
    rader = [
        "---",
        f"id: {id}",
        f"namn: {extra.pop('namn', id.capitalize())}",
        "typ: test",
        f"lada: {lada}",
        "skick: fungerar",
        f"beslut: {beslut}",
        f"ger: [{', '.join(ger)}]",
    ]
    for k, v in extra.items():
        rader.append(f"{k}: {v}")
    rader += ["---", "", "Anteckning."]
    return "\n".join(rader) + "\n"


def projekt_text(id, behover, status="ide", namn=None):
    rader = ["---", f"id: {id}", f"namn: {namn or id}", f"status: {status}", "behover:"]
    for b in behover:
        if isinstance(b, str):
            b = {"tagg": b}
        rader.append(f"  - tagg: {b['tagg']}")
        for k in ("antal", "annars", "notering"):
            if k in b:
                rader.append(f"    {k}: {b[k]}")
    rader += ["---", ""]
    return "\n".join(rader) + "\n"


@pytest.fixture
def skapa_repo(tmp_path):
    def _skapa(prylar=None, projekt=None, taggar=STANDARD_TAGGAR):
        (tmp_path / "prylar").mkdir(exist_ok=True)
        (tmp_path / "projekt").mkdir(exist_ok=True)
        (tmp_path / "taggar.yaml").write_text(taggar, encoding="utf-8")
        for namn, text in (prylar or {}).items():
            (tmp_path / "prylar" / f"{namn}.md").write_text(text, encoding="utf-8")
        for namn, text in (projekt or {}).items():
            (tmp_path / "projekt" / f"{namn}.md").write_text(text, encoding="utf-8")
        return tmp_path

    return _skapa
