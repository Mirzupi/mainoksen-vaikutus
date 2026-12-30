# Toiko mainos lisää ostoja?

588 101 käyttäjän mainoskokeen analyysi. Se erottaa ostot, jotka mainos toi, niistä ostoista, jotka olisi tehty muutenkin, ja laskee, paljonko mainonta saa maksaa.

**Katso työnäyte ja kokeile laskuria:** https://mirzupi.github.io/mainoskoe.html

![14 423 mainoksen nähnyttä osti, heistä noin 4 300 mainoksen ansiosta](kuvat/tulos.png)

## Tulokset

| | Näki mainoksen | Näki tiedotteen |
|---|---|---|
| Käyttäjiä | 564 577 | 23 524 |
| Osti | 2,55 % | 1,79 % |

- Ero on 0,77 prosenttiyksikköä (95 prosentin luottamusväli 0,60–0,94).
- Mainoksen nähneistä osti 14 423, mutta vain noin 4 300 heistä mainoksen ansiosta.
- Tuhat mainosnäyttöä toi noin 0,31 lisäostoa. Jos yhden oston kate olisi 40 €, tuhat näyttöä saisi maksaa enintään noin 12 €. Kate on esimerkki, koska aineistossa ei ole hintoja.

## Näin se toimii

`analyysi.py` tekee neljä asiaa:

1. Tarkistaa, ettei tietoja puutu ja että jokainen käyttäjä on mukana kerran.
2. Vertaa mainoksen nähneitä vertailuryhmään, joka näki samassa paikassa yleishyödyllisen tiedotteen.
3. Tarkistaa, pysyykö tulos samana, kun viikonpäivä, kellonaika ja näyttökertojen määrä vakioidaan. Ero oli 0,78–0,80 prosenttiyksikköä.
4. Laskee mainonnan tuloksen ja korkeimman kannattavan hinnan.

## Rajoitukset

- Aineiston julkaisija ei kerro, mistä yrityksestä tai ajasta data on.
- Arvontaa ryhmiin ei voi varmistaa. Vertailuryhmän käyttäjätunnukset ovat omassa numerosarjassaan, ja ryhmissä on pieniä eroja mainosten määrässä ja ajankohdassa.
- Ero näkyi vasta yli 20 mainosta nähneillä, mutta mainosten määrää ei arvottu. Tulos ei siis todista, että mainosta kannattaa toistaa.
- Laskuri olettaa, että mainos näytetään yhtä usein kuin kokeessa, keskimäärin 25 kertaa käyttäjää kohti.

## Kokeile itse

Lataa `marketing_AB.csv` [Kagglesta](https://www.kaggle.com/datasets/faviovaz/marketing-ab-testing) kansioon `data`.

    pip install -r requirements.txt
    python analyysi.py data/marketing_AB.csv
    python -m pytest testit

## Oma osuuteni

Valitsin aiheen ja aineiston. Analyysin ja sivun toteutuksessa käytin Claude Codea.

## Aineisto

[Marketing A/B Testing](https://www.kaggle.com/datasets/faviovaz/marketing-ab-testing), Kaggle. Lisenssi [CC0](https://creativecommons.org/publicdomain/zero/1.0/deed.fi).
