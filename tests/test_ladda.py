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


def test_fel_form_pa_delar_och_behover(skapa_repo):
    rot = skapa_repo(
        prylar={"a": pryl_text("a", delar="5"),
                "b": pryl_text("b", delar="{namn: x, ger: [mcu]}")},
        projekt={"p": "---\nid: p\nnamn: P\nbehover: true\n---\n"},
    )
    fel = _fel(rot)
    assert any("prylar/a.md" in f and "delar" in f and "lista" in f for f in fel)
    assert any("prylar/b.md" in f and "delar" in f and "lista" in f for f in fel)
    assert any("projekt/p.md" in f and "behover" in f and "lista" in f for f in fel)


def test_trasig_taggar_yaml_lista(skapa_repo):
    assert any("taggar.yaml" in f for f in _fel(skapa_repo(taggar="- strom\n- mcu\n")))


def test_trasig_taggar_yaml_strang(skapa_repo):
    fel = _fel(skapa_repo(taggar="strom: 12v\n"))
    assert any("taggar.yaml" in f and "strom" in f for f in fel)


def test_trasig_taggar_yaml_format(skapa_repo):
    fel = _fel(skapa_repo(taggar="kontakt: [SMA]\n"))
    assert any("taggar.yaml" in f and "SMA" in f for f in fel)
