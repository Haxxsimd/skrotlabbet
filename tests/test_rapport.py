import subprocess
import sys
from pathlib import Path

from conftest import projekt_text, pryl_text

from skrot.ladda import ladda
from skrot.matcha import matcha
from skrot.rapport import GENERERAD, rendera

CLI = Path(__file__).resolve().parent.parent / "verktyg" / "oversikt.py"


def _rendera(rot):
    data = ladda(rot)
    return rendera(data, matcha(data))


def test_rubrik_och_genererad_rad(skapa_repo):
    ut = _rendera(skapa_repo())
    assert ut.startswith("<!-- GENERERAD av verktyg/oversikt.py – redigera inte för hand -->")
    assert ut.startswith(GENERERAD)
    for rubrik in ("## Projekt", "## Inköpslista", "## Prylar per låda", "## Oanvända prylar"):
        assert rubrik in ut


def test_projektrad(skapa_repo):
    e1100 = pryl_text("e1100", namn="E1100", ger=[], lada="L02",
                      delar="[{namn: vibrationsmotor, ger: [aktuator/vibration]}]")
    rot = skapa_repo(
        prylar={"rad": pryl_text("rad", namn="Retevis", ger=["radio/cb-27mhz"], lada="L03"),
                "e1100": e1100},
        projekt={"cb": projekt_text("cb", ["radio", "aktuator", "strom/12v-batteri",
                                           {"tagg": "mcu", "annars": "bygg"}],
                                    namn="CB-station")},
    )
    ut = _rendera(rot)
    assert "### CB-station – 2/4" in ut
    assert "✅ `radio` ← [Retevis](prylar/rad.md) (L03)" in ut
    assert "← vibrationsmotor ur [E1100](prylar/e1100.md) (L02)" in ut
    assert "❌ `strom/12v-batteri` → köp" in ut
    assert "❌ `mcu` → bygg" in ut


def test_sortering(skapa_repo):
    rot = skapa_repo(
        prylar={"uno": pryl_text("uno")},
        projekt={
            "a": projekt_text("a", ["radio"], namn="Noll"),
            "b": projekt_text("b", ["mcu"], namn="Hel"),
            "c": projekt_text("c", ["mcu"], namn="Klar", status="klar"),
        },
    )
    ut = _rendera(rot)
    assert ut.index("### Hel") < ut.index("### Noll") < ut.index("### Klar")


def test_inkopslista_summerar(skapa_repo):
    rot = skapa_repo(projekt={
        "a": projekt_text("a", ["strom/12v-batteri"], namn="Alfa"),
        "b": projekt_text("b", ["strom/12v-batteri"], namn="Beta"),
    })
    ut = _rendera(rot)
    inkop = ut.split("## Inköpslista")[1].split("## ")[0]
    rader = [r for r in inkop.splitlines() if "strom/12v-batteri" in r]
    assert len(rader) == 1 and "Alfa" in rader[0] and "Beta" in rader[0]


def test_lada_tabell_och_aao(skapa_repo):
    rot = skapa_repo(prylar={"x": pryl_text("x", namn="Sladd åäö", lada="L07")})
    ut = _rendera(rot)
    assert "| L07 | [Sladd åäö](prylar/x.md) |" in ut


def _kor(*args):
    return subprocess.run([sys.executable, str(CLI), *args], capture_output=True, text=True)


def test_cli_valideringsfel_exit_2(skapa_repo):
    rot = skapa_repo(prylar={"x": pryl_text("x", beslut="sälj")})
    r = _kor("--rot", str(rot))
    assert r.returncode == 2 and "prylar/x.md" in r.stderr
    assert not (rot / "OVERSIKT.md").exists()


def test_cli_kontroll(skapa_repo):
    rot = skapa_repo(prylar={"uno": pryl_text("uno")})
    assert _kor("--rot", str(rot), "--kontroll").returncode == 1
    assert _kor("--rot", str(rot)).returncode == 0
    assert (rot / "OVERSIKT.md").read_text(encoding="utf-8").startswith(GENERERAD)
    assert _kor("--rot", str(rot), "--kontroll").returncode == 0


def test_cli_fel_form_ger_ingen_traceback(skapa_repo):
    rot = skapa_repo(prylar={"x": pryl_text("x", delar="5")})
    r = _kor("--rot", str(rot))
    assert r.returncode == 2 and "Traceback" not in r.stderr and "prylar/x.md" in r.stderr
