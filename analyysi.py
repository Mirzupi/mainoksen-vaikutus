"""Mainoskokeen analyysi: toiko mainos lisää ostoja, ja paljonko se saa maksaa?

Käyttö: python analyysi.py data/marketing_AB.csv
"""
import sys

import pandas as pd

Z = 1.96  # 95 prosentin luottamusväli
RAJAT = [0, 5, 10, 20, 50, 100, float("inf")]
LUOKAT = ["1–5", "6–10", "11–20", "21–50", "51–100", "yli 100"]


def lue(polku):
    d = pd.read_csv(polku)
    d = d.rename(columns={"test group": "ryhma", "total ads": "naytot",
                          "most ads day": "paiva", "most ads hour": "tunti"})
    if d.isna().any().any() or d["user id"].duplicated().any():
        raise ValueError("Aineistossa on puuttuvia arvoja tai sama käyttäjä kahdesti")
    d["osti"] = d["converted"].astype(int)
    d["mainos"] = d["ryhma"].eq("ad")
    d["luokka"] = pd.cut(d["naytot"], RAJAT, labels=LUOKAT)
    return d


def vaikutus(d):
    """Ostaneiden osuudet ja niiden ero luottamusväleineen."""
    a, b = d.loc[d["mainos"], "osti"], d.loc[~d["mainos"], "osti"]
    p, q = a.mean(), b.mean()
    virhe = (p * (1 - p) / len(a) + q * (1 - q) / len(b)) ** 0.5
    ero = p - q
    return {"mainos": p, "tiedote": q, "ero": ero, "ala": ero - Z * virhe, "yla": ero + Z * virhe}


def vakioitu_ero(d, sarakkeet):
    """Ero, kun ryhmiä verrataan vain samanlaisten käyttäjien kesken."""
    g = d.groupby(sarakkeet + ["mainos"], observed=True)["osti"].agg(["mean", "count"]).unstack("mainos").dropna()
    paino = g["count"].sum(axis=1)
    return ((g["mean"][True] - g["mean"][False]) * paino).sum() / paino.sum()


def laskuri(tulos, naytot_per_kayttaja, naytot, hinta_per_1000, kate):
    """Mainonnan tulos ja korkein kannattava tuhannen näytön hinta."""
    per_naytto = {k: tulos[k] / naytot_per_kayttaja for k in ("ero", "ala", "yla")}
    lisaostot = naytot * per_naytto["ero"]
    return {"lisaostot": lisaostot,
            "voitto": lisaostot * kate - naytot / 1000 * hinta_per_1000,
            "hintakatto": {k: v * 1000 * kate for k, v in per_naytto.items()}}


def main(polku):
    d = lue(polku)
    m = d[d["mainos"]]
    t = vaikutus(d)
    lisa = t["ero"] * len(m)
    print(f"Käyttäjiä {len(d)}: mainos {len(m)}, tiedote {len(d) - len(m)}")
    print(f"Osti: mainos {t['mainos']:.2%}, tiedote {t['tiedote']:.2%}")
    print(f"Ero {t['ero'] * 100:.2f} %-yks. (95 %:n väli {t['ala'] * 100:.2f}–{t['yla'] * 100:.2f})")
    print(f"Ostajia {m['osti'].sum()}, joista mainoksen ansiosta noin {lisa:.0f} ({lisa / m['osti'].sum():.0%})")

    print("\nEro, kun muu tekijä on vakioitu (%-yks.)")
    for s in (["paiva"], ["tunti"], ["luokka"], ["paiva", "luokka"]):
        print(f"  {' ja '.join(s)}: {vakioitu_ero(d, s) * 100:.2f}")

    print("\nOstaneiden osuus näyttökertojen mukaan (%)")
    print((d.pivot_table(index="luokka", columns="ryhma", values="osti", observed=True) * 100).round(2).to_string())

    l = laskuri(t, m["naytot"].mean(), 1_000_000, 8, 40)
    print("\nEsimerkki: miljoona näyttöä, 8 € / 1 000 näyttöä, kate 40 € / osto")
    print(f"  lisäostoja {l['lisaostot']:.0f}, voitto {l['voitto']:.0f} €, hintakatto {l['hintakatto']['ero']:.2f} €")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
