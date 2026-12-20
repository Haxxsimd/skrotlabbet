from conftest import projekt_text, pryl_text

from skrot.ladda import ladda
from skrot.matcha import matcha, oanvanda, uppfyller


def _status(rot, projekt_id):
    return next(s for s in matcha(ladda(rot)) if s.projekt.id == projekt_id)


def test_prefix_kraver_snedstreck():
    assert uppfyller("mcu/arduino-uno", "mcu")
    assert uppfyller("mcu", "mcu")
    assert not uppfyller("strom/12v-batteri", "strom/12v")
    assert not uppfyller("mcu", "mcu/arduino-uno")


def test_uppfyllt_av_pryl(skapa_repo):
    rot = skapa_repo(prylar={"uno": pryl_text("uno")}, projekt={"p": projekt_text("p", ["mcu"])})
    bs = _status(rot, "p").behov[0]
    assert bs.uppfyllt and bs.kallor[0].pryl.id == "uno" and bs.kallor[0].del_namn is None


def test_slang_och_salt_raknas_inte(skapa_repo):
    rot = skapa_repo(prylar={"uno": pryl_text("uno", beslut="salt")},
                     projekt={"p": projekt_text("p", ["mcu"])})
    bs = _status(rot, "p").behov[0]
    assert bs.uppfyllt is False and bs.kallor == []


def test_delar_raknas_med_delnamn(skapa_repo):
    e1100 = pryl_text("e1100", ger=[], delar="[{namn: vibrationsmotor, ger: [aktuator/vibration]}]")
    rot = skapa_repo(prylar={"e1100": e1100}, projekt={"p": projekt_text("p", ["aktuator"])})
    bs = _status(rot, "p").behov[0]
    assert bs.uppfyllt and bs.kallor[0].del_namn == "vibrationsmotor"


def test_hela_prylar_fore_delar(skapa_repo):
    a = pryl_text("a", ger=[], delar="[{namn: motor, ger: [aktuator/vibration]}]")
    b = pryl_text("b", ger=["aktuator/vibration"])
    rot = skapa_repo(prylar={"a": a, "b": b}, projekt={"p": projekt_text("p", ["aktuator"])})
    assert [k.pryl.id for k in _status(rot, "p").behov[0].kallor] == ["b", "a"]


def test_antal(skapa_repo):
    proj = {"p": projekt_text("p", [{"tagg": "mcu", "antal": 2}])}
    rot = skapa_repo(prylar={"uno": pryl_text("uno")}, projekt=proj)
    assert _status(rot, "p").behov[0].uppfyllt is False
    rot = skapa_repo(prylar={"uno": pryl_text("uno", antal=2)}, projekt=proj)
    assert _status(rot, "p").behov[0].uppfyllt is True


def test_reserverad_for_annat_projekt(skapa_repo):
    rot = skapa_repo(
        prylar={"uno": pryl_text("uno", reserverad="b")},
        projekt={"a": projekt_text("a", ["mcu"]), "b": projekt_text("b", ["mcu"])},
    )
    bs_a = _status(rot, "a").behov[0]
    assert bs_a.uppfyllt is False
    assert bs_a.kallor[0].reserverad_for == "b"
    assert _status(rot, "b").behov[0].uppfyllt is True


def test_klara_och_totalt(skapa_repo):
    rot = skapa_repo(
        prylar={"uno": pryl_text("uno"), "rad": pryl_text("rad", ger=["radio/cb-27mhz"])},
        projekt={"p": projekt_text("p", ["mcu", "radio", "strom/12v"])},
    )
    s = _status(rot, "p")
    assert (s.klara, s.totalt) == (2, 3)


def test_oanvanda(skapa_repo):
    rot = skapa_repo(
        prylar={
            "uno": pryl_text("uno"),
            "rad": pryl_text("rad", ger=["radio/cb-27mhz"]),
            "skrap": pryl_text("skrap", ger=["radio/cb-27mhz"], beslut="slang"),
            "klar": pryl_text("klar", ger=["strom/12v"]),
        },
        projekt={
            "p": projekt_text("p", ["mcu"]),
            "k": projekt_text("k", ["strom"], status="klar"),
        },
    )
    data = ladda(rot)
    ids = [p.id for p in oanvanda(data, matcha(data))]
    assert ids == ["klar", "rad"]


def test_reserverad_i_klart_projekt_ar_inte_oanvand(skapa_repo):
    rot = skapa_repo(
        prylar={"uno": pryl_text("uno", reserverad="k")},
        projekt={"k": projekt_text("k", ["mcu"], status="klar")},
    )
    data = ladda(rot)
    assert oanvanda(data, matcha(data)) == []
