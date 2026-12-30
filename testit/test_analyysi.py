import sys
from pathlib import Path

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).parents[1]))
from analyysi import laskuri, lue, vaikutus, vakioitu_ero


def aineisto(rivit):
    """rivit: (ryhmä, ostajia, käyttäjiä, näyttöjä)"""
    r = [(g, i < ostajia, n) for g, ostajia, kpl, n in rivit for i in range(kpl)]
    d = pd.DataFrame(r, columns=["test group", "converted", "total ads"])
    d.insert(0, "user id", range(len(d)))
    return d.assign(**{"most ads day": "Monday", "most ads hour": 12})


def tallenna(d, tmp_path):
    d.to_csv(tmp_path / "d.csv", index=False)
    return tmp_path / "d.csv"


def test_vaikutus_on_osuuksien_ero(tmp_path):
    t = vaikutus(lue(tallenna(aineisto([("ad", 30, 1000, 10), ("psa", 10, 500, 10)]), tmp_path)))
    assert t["ero"] == pytest.approx(0.01)
    assert t["ala"] < t["ero"] < t["yla"]


def test_vakiointi_poistaa_nayttomaarien_vaaristyman(tmp_path):
    # Mainoksella ei ole vaikutusta, mutta paljon näyttöjä saavia on mainosryhmässä enemmän
    d = lue(tallenna(aineisto([("ad", 1, 100, 3), ("ad", 40, 400, 60),
                               ("psa", 4, 400, 3), ("psa", 10, 100, 60)]), tmp_path))
    assert vaikutus(d)["ero"] > 0.04
    assert vakioitu_ero(d, ["luokka"]) == pytest.approx(0)


def test_hintakatolla_voitto_on_nolla():
    t = {"ero": 0.0077, "ala": 0.0060, "yla": 0.0094}
    katto = laskuri(t, 25, 1_000_000, 8, 40)["hintakatto"]["ero"]
    assert laskuri(t, 25, 1_000_000, katto, 40)["voitto"] == pytest.approx(0)


def test_sama_kayttaja_kahdesti_hylataan(tmp_path):
    d = aineisto([("ad", 1, 2, 1), ("psa", 1, 2, 1)])
    d["user id"] = 1
    with pytest.raises(ValueError):
        lue(tallenna(d, tmp_path))
