import pytest
from conftest import projekt_text, pryl_text

from skrot.ladda import Valideringsfel, ladda


def _fel(rot):
    with pytest.raises(Valideringsfel) as e:
        ladda(rot)
    return e.value.fel


def test_laddar_pryl_och_projekt(skapa_repo):
    rot = skapa_repo(
        prylar={"uno": pryl_text("uno")},
        projekt={"p": projekt_text("p", ["mcu"])},
    )
    data = ladda(rot)
    assert len(data.prylar) == 1
    p = data.prylar[0]
    assert p.antal == 1 and p.delar == [] and p.reserverad is None
    assert p.ger == ["mcu/arduino-uno"]
    assert len(data.projekt) == 1
    b = data.projekt[0].behover[0]
    assert b.antal == 1 and b.annars == "kop" and b.notering == ""
    assert "mcu" in data.taggar and "mcu/arduino-uno" in data.taggar


def test_ogiltigt_beslut_ger_fel_med_filnamn(skapa_repo):
    rot = skapa_repo(prylar={"x": pryl_text("x", beslut="sälj")})
    fel = _fel(rot)
    assert any("prylar/x.md" in f and "beslut" in f for f in fel)


def test_saknad_front_matter(skapa_repo):
    rot = skapa_repo(prylar={"x": "Bara text, ingen front matter.\n"})
    assert any("prylar/x.md" in f for f in _fel(rot))


def test_trasig_yaml(skapa_repo):
    rot = skapa_repo(prylar={"x": "---\nid: [x\n---\n"})
    assert any("prylar/x.md" in f for f in _fel(rot))


def test_okand_tagg(skapa_repo):
    rot = skapa_repo(prylar={"x": pryl_text("x", ger=["mcu/esp32"])})
    assert any("mcu/esp32" in f and "prylar/x.md" in f for f in _fel(rot))


def test_okand_tagg_i_projekt(skapa_repo):
    rot = skapa_repo(projekt={"p": projekt_text("p", ["antenn/27mhz"])})
    assert any("antenn/27mhz" in f for f in _fel(rot))


def test_dubbelt_id(skapa_repo):
    rot = skapa_repo(prylar={"a": pryl_text("a"), "b": pryl_text("a")})
    assert any("a" in f for f in _fel(rot))


def test_id_matchar_inte_filnamn(skapa_repo):
    rot = skapa_repo(prylar={"a": pryl_text("b")})
    assert any("prylar/a.md" in f and "id" in f for f in _fel(rot))


def test_reserverad_okant_projekt(skapa_repo):
    rot = skapa_repo(prylar={"a": pryl_text("a", reserverad="finns-inte")})
    assert any("finns-inte" in f for f in _fel(rot))


def test_tom_repo(skapa_repo):
    data = ladda(skapa_repo())
    assert data.prylar == [] and data.projekt == []


def test_alla_fel_samlas(skapa_repo):
    rot = skapa_repo(prylar={"x": "trasig\n", "y": pryl_text("y", beslut="nej")})
    assert len(_fel(rot)) == 2
