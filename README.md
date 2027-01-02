# Wat kost bezorgen in Nederland?

Op 20 december 2026 vergeleek Bright Kitchen 13.443 vermeldingen op Thuisbezorgd.nl. De mediane bezorgkosten waren **€ 1,79**. Het mediane minimum bestelbedrag was **€ 10,95**.

Bij **€ 12,50** aan eten en drinken haal je bij 7.927 vermeldingen het bestelminimum (59,0%). Bij **€ 15** zijn dat er 10.891 (81,0%). De bezorgkosten tellen hierbij niet mee.

[Vergelijk je eigen plaats](https://brightkitchen.nl/pos/bezorgkosten-vergelijken/) · [Download de twee pagina’s met alle plaatsen (pdf)](https://brightkitchen.nl/pos/bezorgkosten-vergelijken/bezorgkosten-nederland-2026-12-20.pdf)

## Hoe ver komt een gast met € 15 inclusief bezorging?

Bij **9.352 van de 13.443 vermeldingen (69,6%)** was het minimum plus de bezorgkosten hooguit € 15. Laat je de bezorgkosten weg, dan past het minimum bij 10.891 vermeldingen. Bij **1.539** past het minimum dus wel, maar komt het totaal door de bezorgkosten boven € 15 uit.

| Gebied | Vermeldingen | Minimum past | Inclusief bezorging past | Door bezorging boven € 15 |
|:--|--:|--:|--:|--:|
| [Amsterdam](https://brightkitchen.nl/pos/bezorgkosten-vergelijken/#budget-plaats-amsterdam-1500) | 1.670 | 1.509 | 1.437 | 72 |
| [Rotterdam](https://brightkitchen.nl/pos/bezorgkosten-vergelijken/#budget-plaats-rotterdam-1500) | 906 | 810 | 741 | 69 |
| [Den Haag](https://brightkitchen.nl/pos/bezorgkosten-vergelijken/#budget-plaats-den-haag-1500) | 785 | 677 | 616 | 61 |
| [Utrecht](https://brightkitchen.nl/pos/bezorgkosten-vergelijken/#budget-plaats-utrecht-1500) | 476 | 424 | 398 | 26 |
| [Groningen](https://brightkitchen.nl/pos/bezorgkosten-vergelijken/#budget-plaats-groningen-1500) | 295 | 281 | 260 | 21 |

We tellen het getoonde minimum en de bezorgkosten **van dezelfde vermelding** bij elkaar op. Een gast moet ook echt een combinatie van gerechten voor dat bedrag kunnen samenstellen. Servicekosten, kortingen en de precieze gerechten zijn buiten beschouwing gelaten. Met de [grafiek per plaats en de rekenmethode](https://brightkitchen.nl/pos/bezorgkosten-vergelijken/#bestelbudget) kun je ook € 10, € 12,50, € 20 of € 25 testen.

## In welke plaats past een klein budget vaker?

Bij € 10 is het aandeel passende vermeldingen in Rotterdam groter dan in Amsterdam. Bij € 15 draait dat om.

| Budget inclusief bezorging | Amsterdam | Rotterdam |
|:--|--:|--:|
| [€ 10](https://brightkitchen.nl/pos/dark-kitchen/#vergelijk-amsterdam-met-rotterdam-1000) | 53 / 1.670 (3,2%) | 68 / 906 (7,5%) |
| [€ 15](https://brightkitchen.nl/pos/dark-kitchen/#vergelijk-amsterdam-met-rotterdam-1500) | 1.437 / 1.670 (86,0%) | 741 / 906 (81,8%) |

Bij **467 van de 990 plaatsparen** wisselde de volgorde als we van € 10 naar € 15 gingen. Dat zijn alle mogelijke combinaties van twee verschillende plaatsen, elk één keer. In 241 van die 467 gevallen was het verschil bij beide budgetten minimaal 3 procentpunt. Beperk je de vergelijking tot de 26 plaatsen met minstens 100 vermeldingen, dan wisselen 155 van de 325 paren. Een paar is geen onafhankelijke waarneming. Dezelfde plaats komt in meerdere vergelijkingen terug.

Gebruik het getoonde minimum en de bezorgkosten om te toetsen of je menu aantrekkelijk geprijsd is voor een kleine bestelling. Dit is één momentopname van tarieven per vermelding. De uitkomst zegt niets over verkoopaantallen, de vraag naar een bezorgmerk of de kans dat een gerecht voor het budget beschikbaar is.

### Zelf narekenen

Bewaar [vergelijk.py](vergelijk.py) met de map [data](data/) ernaast. Het script gebruikt alleen Python 3.9 of nieuwer, leest lokaal [bestelbudget.csv](data/bestelbudget.csv) en vergelijkt de breuken vóór afronding. Een gelijke stand telt niet als wissel.

```sh
python3 vergelijk.py Amsterdam Rotterdam
python3 vergelijk.py "Den Haag" Utrecht --csv > vergelijking.csv
python3 vergelijk.py --wissels
```

De laatste opdracht toont eerst de plaats met het grotere aandeel bij € 10, daarna de plaats met het grotere aandeel bij € 15. Met `--wissels --csv` krijg je alle wissels als puntkomma-gescheiden tabel. [Vergelijk twee plaatsen in je browser](https://brightkitchen.nl/pos/dark-kitchen/#vergelijk-amsterdam-met-rotterdam-1000) om de onderliggende aantallen te bekijken en een grafiek te delen.

## Wat verandert er bij € 2,50 meer?

| Plaats | Vermeldingen | Minimum t/m € 12,50 | Minimum t/m € 15 | Verschil |
|:--|--:|--:|--:|--:|
| Amsterdam | 1.670 | 1.339 | 1.509 | 170 |
| Rotterdam | 906 | 682 | 810 | 128 |
| Den Haag | 785 | 560 | 677 | 117 |
| Utrecht | 476 | 354 | 424 | 70 |
| Groningen | 295 | 233 | 281 | 48 |

Stel dat een gast in [Rotterdam](https://brightkitchen.nl/pos/bezorgkosten-vergelijken/#plaats-rotterdam) één gerecht van € 12,50 wil bestellen. Bij 128 van de 906 vermeldingen valt het bestelminimum tussen € 12,50 (exclusief) en € 15 (inclusief). Met bijvoorbeeld een bijgerecht van € 2,50 haalt die gast daar ook het minimum. Of een specifieke aanbieder daadwerkelijk bij de gast bezorgt, hangt af van adres en tijdstip.

## Leg de cijfers naast je menukaart

[Kies een van de 45 plaatsen en download één A4](https://brightkitchen.nl/rapport/#bezorgcijfers). Je ziet per plaats de bezorgkosten, het bestelminimum en de aantallen bij vijf bestelbedragen. Je hebt geen account nodig.

Pak een gerecht dat je vaak los verkoopt. Ligt de prijs onder jouw minimum? Bereken wat een gast minstens moet bijbestellen en bekijk of je een passend bijgerecht voor dat bedrag aanbiedt. Bij een hoofdgerecht van € 12,50 en een minimum van € 15 is het verschil € 2,50. Bezorgkosten tellen hierbij niet mee.

[Bereken je eigen minimum](https://brightkitchen.nl/pos/minimum-bestelbedrag-berekenen/) met de kosten per rit en het bedrag dat je per order wilt overhouden. Controleer daarna op de [checklist voor je eerste bezorgdienst](https://bright-kitchen-team.github.io/bright-pos/#winkelmand) wat je gast in elk geval moet uitgeven.

## De bestanden gebruiken

| Bestand | Inhoud |
|:--|:--|
| [plaatsen.csv](data/plaatsen.csv) | 45 plaatsen met elk minstens 50 vermeldingen, samen 8.945 vermeldingen |
| [steekproef.csv](data/steekproef.csv) | Eén totaal voor alle 13.443 vermeldingen, inclusief de 45 plaatsen en 4.498 vermeldingen elders |
| [bestelbudget.csv](data/bestelbudget.csv) | 230 rijen met vijf budgetten per plaats en voor de hele steekproef, inclusief de invloed van bezorgkosten |
| [datapackage.json](datapackage.json) | Bronnen, veldnamen, eenheden, gegevenstypen en controlesommen |

Gebruik de aparte totaalrij voor de hele steekproef. Tel die nooit op bij de plaatsen. De csv-bestanden gebruiken UTF-8 en een komma als scheidingsteken. Alle bedragen staan in **eurocenten**. Voor Excel vind je op de [onderzoekspagina](https://brightkitchen.nl/pos/bezorgkosten-vergelijken/#methode) ook bestanden met bedragen in euro’s en een decimale komma.

- In `bestelbudget.csv` is de combinatie peildatum, gebied en budget uniek. Kies één budget. Dezelfde vermelding kan bij meerdere budgetten meetellen. Trek `inclusief_bezorgkosten_past` van `minimum_past` af om het laatste aantal te controleren.
- `bezorgkosten_nul` telt hoeveel vermeldingen € 0 als bezorgkosten toonden. Er kunnen nog servicekosten gelden.
- `minimum_tm_1250` telt hoeveel vermeldingen een minimum van € 12,50 of lager hadden. De vijf aantallen zijn cumulatief. Trek twee kolommen van elkaar af om een interval te berekenen.
- `p25` en `p75` zijn het 25e en 75e percentiel. Per percentiel ronden we de rang naar boven af. Bij een even aantal is de mediaan het gemiddelde van de twee middelste bedragen, afgerond op centen.

Met Python 3 kun je in de hoofdmap voor elke plaats het verschil uit de tabel berekenen.

```python
import csv

with open("data/plaatsen.csv", encoding="utf-8", newline="") as bestand:
    for rij in csv.DictReader(bestand):
        verschil = int(rij["minimum_tm_1500"]) - int(rij["minimum_tm_1250"])
        print(rij["gebied"], verschil)
```

Dit voorbeeld reproduceert de vergelijking bij € 15 voor de hele steekproef.

```python
import csv

with open("data/bestelbudget.csv", encoding="utf-8", newline="") as bestand:
    rij = next(r for r in csv.DictReader(bestand)
               if r["gebied"] == "Hele steekproef" and int(r["budget_cent"]) == 1500)
    aantal = int(rij["inclusief_bezorgkosten_past"])
    verschil = int(rij["minimum_past"]) - aantal
    print(aantal, verschil, round(100 * aantal / int(rij["vermeldingen"]), 1))
```

## Wat is er gemeten?

Bright Kitchen gebruikte de laatste meting van die zondag per meetpunt. Voor elke vermelding telde één vooraf gekozen meetpunt op hoogstens 950 meter hemelsbreed. De steekproef omvat 1.714 meetpunten. Plaats en postcode moesten bekend zijn, beide tarieven geldig en het minimum positief. Vermeldingen die expliciet buiten het bezorggebied vielen zijn weggelaten.

De plaats is die van de aanbieder. Eén keuken kan meerdere merken aanbieden en er kunnen winkels tussen zitten. Elke vermelding telt één keer, ongeacht het aantal bestellingen. De steekproef is een momentopname. We hebben de actuele beschikbaarheid, servicekosten en eindprijs bij het afrekenen niet gecontroleerd. De cijfers zeggen niets over het aantal bestellingen dat een wijziging in je minimum oplevert.

**Bron**  
Bright Kitchen, [Bezorgkosten en minimum bestelbedrag in Nederland, 20 december 2026](https://brightkitchen.nl/pos/bezorgkosten-vergelijken/#methode). Vermeld bij het delen ook de peildatum, het gebied en het aantal vermeldingen.

## Eén boodschappenlijst, drie winkelwagens

[Bekijk de film van 30 seconden](https://brightkitchen.nl/pos/demo/inkopen/) en [open de lijst met zeven verpakkingen](https://brightkitchen.nl/pos/inkooplijst-maken/#uit-de-video). Kies op één scherm je aantallen voor QSTA, Bay Leaf en TakeAware. Verander de leverancier van één product en de winkelwagens veranderen direct mee. De gratis demo werkt zonder account en plaatst geen bestellingen.

[![Probeer de voorbeeldlijst met zeven verpakkingen bij drie leveranciers](inkoop/zeven-verpakkingen.png)](https://brightkitchen.nl/pos/inkooplijst-maken/#uit-de-video)

**Probeer één extra doos friet.** Druk bij friet op **+** en kies **Bekijk winkelwagens**. Je ziet nu bij QSTA vier dozen friet en één doos burgers. De twee pakken cheddar en het pak bakjes bij de andere leveranciers blijven gelijk.

Zoek op de inkooppagina eerst je leverancier. Je ziet per webshop of je moet inloggen, als gast kunt werken of zelf het aantal invult. Kies je leveranciers en ga in hetzelfde tabblad door naar de aanmelding van je restaurant. In de testversie van de POS kun je voor ondersteunde leveranciers producten koppelen en hun winkelwagens vullen. Je controleert de leverdatum en bevestigt in elke webshop.

[Plak je eigen lijst uit Excel of WhatsApp](https://brightkitchen.nl/pos/inkooplijst-maken/#lijst-plakken). Controleer de aantallen per leverancier voordat je iets toevoegt. Probeer het met de [lunch voor 40 gasten](inkoop/#van-een-appje-naar-twee-bestellijsten). Je hebt geen account nodig om je lijst te maken.

[Hoe werkt Inkopen en hoe begin je met je eigen lijst?](inkoop/)

### Wanneer is een grotere zak voordeliger?

Voor 24 pizza’s met 125 gram mozzarella heb je 3 kg nodig. Eén grote en één kleine zak kosten in ons [rekenvoorbeeld voor de pizzeria](https://bright-kitchen-team.github.io/bright-pos/#kiloprijs) samen € 21,50. Voor 40 pizza’s zijn twee grote zakken voordeliger.

[Vergelijk je eigen verpakkingen per kilo, liter of stuk](https://brightkitchen.nl/pos/prijs-per-kilo-berekenen/). Je kunt de aantallen daarna in je eigen inkooplijst overnemen.

## Oefen de dienst met je team

[Open vier oefenbonnen](https://bright-kitchen-team.github.io/bright-pos/oefenbonnen/) of [druk het werkblad af (pdf)](https://bright-kitchen-team.github.io/bright-pos/oefenbonnen/oefenbonnen.pdf). De een leest voor, de ander beslist. Je kunt de uitkomst meteen controleren in de demo, zonder een echte bestelling te plaatsen.

- Haalt de gast met twee porties friet en mayonaise het minimum op de [bestelsite van de snackbar](https://brightkitchen.nl/pos/eigen-bestelsite/#proefbestelling-snackbar)?
- Welke van de [twee pizzabonnen](https://brightkitchen.nl/pos/kassasysteem-pizzeria/#balie) is al betaald?
- Kun je de [twee bezorgritten combineren](https://brightkitchen.nl/pos/bezorgsoftware/#ritten-combineren) zonder dat je te laat komt?
- Wie ontvangt de bijdrage van de gast? [Vergelijk de kosten van Sitedish en Bright POS voor een week](https://brightkitchen.nl/pos/sitedish-alternatief/#maandkosten).

## Controleer de uitbetaling van je eerste week

[Oefen een betaalweek met 37 orders](https://bright-kitchen-team.github.io/bright-pos/#betaalweek). De oefening gebruikt fictieve gegevens van zondag tot en met zaterdag. Alle gasten betalen online via iDEAL of Wero. Je hoeft geen omzet of bankgegevens te delen.

Open [de zeven dagtotalen](data/betaalweek.csv) en tel de laatste drie kolommen op. De eerste is de omzet van het restaurant vóór inhoudingen, de tweede de servicekosten van Sitedish en de derde wat gasten afrekenden. Met de fictieve inhouding van € 21,90 inclusief btw komt de bankstorting uit op € 940,10. Begin je bij de restaurantomzet van € 962? De bijdragen van de gasten aan Sitedish zijn er dan al uit.

Je kunt de som ook lokaal controleren met Python 3 zonder extra pakketten.

```sh
python3 betaalweek.py
```

Gebruik bij een echte controle de [specificatie van Sitedish](https://intercom.help/sitedish-us/nl/articles/10907092-online-betalingen) van die week. Met het [gratis rekenblad voor kassaoffertes](https://brightkitchen.nl/pos/restaurant-kassa-kiezen/#kassakosten-excel) zie je ook wat er verandert als je gast bij een andere aanbieder hetzelfde bedrag blijft afrekenen.

## Wat blijft er over van een afhaalbon van € 20,50?

Wil je de prijs voor je gasten gelijk houden als je van kassa wisselt? Vergelijk het bedrag in het laatste betaalscherm. Het verschil tussen twee menuprijzen vertelt maar een deel van het verhaal.

| Per afhaalorder op je eigen bestelsite | Sitedish | Bright POS, zelfde eindprijs | Bright POS, zelfde menuprijs |
|---|---:|---:|---:|
| Gerechten | € 20,00 | € 19,91 | € 20,00 |
| Servicekosten gast | € 0,50 | € 0,59 | € 0,59 |
| **Gast betaalt** | **€ 20,50** | **€ 20,50** | **€ 20,59** |
| Servicekosten naar Sitedish | − € 0,50 | € 0,00 | € 0,00 |
| Transactie Sitedish of site Bright Kitchen | − € 0,30 | − € 0,29 | − € 0,29 |
| Mollie bij Bright POS | € 0,00 | − € 0,32 | − € 0,32 |
| **Voor je restaurant vóór vaste en andere kosten** | **€ 19,70** | **€ 19,89** | **€ 19,98** |

Bij Sitedish gaat € 0,50 per transactie naar Sitedish. Bij Bright POS ontvangt het restaurant € 0,59. Reken met één geslaagde iDEAL- of Wero-betaling per bestelling, één vestiging en 30 dagen.

- **Dezelfde menuprijs.** Je betaalt bij Bright POS € 0,29 plus € 0,32 en ontvangt € 0,59. Dat kost je € 0,02 per order. Bij 500 orders is dat € 10. De gasten betalen samen € 45 extra.
- **Dezelfde eindprijs.** Verlaag het totaal van de gerechten met € 0,09. Je levert dan zelf die € 45 aan menuomzet in. Samen met de € 10 is dat € 55. Bij Sitedish betaal je € 30 abonnement en € 150 transactiekosten.
- **Wat mag de overstap kosten?** Bij dezelfde eindprijs is het verschil € 125. Loopt het Sitedish-abonnement door, dan is er € 95 ruimte. Met bijvoorbeeld € 130 extra aan apparatuur in deze 30 dagen is Sitedish dus € 5 of € 35 goedkoper.

[Wissel tussen 100, 500 en 1.000 afhaalorders](https://bright-kitchen-team.github.io/bright-pos/#gelijke-eindprijs) of open [alle twaalf uitkomsten in CSV](data/afhaalbonnen.csv). Alle bedragen in het bestand zijn hele eurocenten. Met `python3 afhaalbonnen.py` controleer je de twaalf regels zonder extra pakketten. Je kunt ook [je eigen betaalafspraak en overige kosten invullen](https://brightkitchen.nl/pos/sitedish-alternatief/#maandkosten).

Dit rekenvoorbeeld is van Bright Kitchen, de maker van Bright POS. De kassakern is gratis. We vergelijken gepubliceerde tarieven vóór btw-verrekening. Andere diensten, terugbetalingen, kortingen, bezorgplatforms en apparatuur vallen buiten de bedragen per bon. Stem de btw-basis en betaalmethoden af op je eigen contract. Bronnen gecontroleerd op 2 januari 2027 zijn [Sitedish](https://www.sitedish.nl/oplossingen/alternatief-voor-thuisbezorgd/), [de servicekosten van Sitedish](https://intercom.help/sitedish-us/nl/articles/18557086-servicekosten-per-1-december-veelgestelde-vragen), [Bright POS](https://brightkitchen.nl/pos/kosten-berekenen/) en [Mollie](https://www.mollie.com/nl/pricing).

## Wat hield je restaurant over aan TopRank?

[Vergelijk drie weken met fictieve orders](https://bright-kitchen-team.github.io/bright-pos/toprank/) of [download het rekenblad voor Excel](https://bright-kitchen-team.github.io/bright-pos/toprank/TopRank-weekvergelijking.xlsx). Vul één actieweek en twee weken zonder promotie in. Tel bestellingen via Thuisbezorgd én je eigen kanalen, steeds op dezelfde dagen en uren.

| Tijdens de gekozen uren | Week 1 | Week 2 | Met TopRank |
|:--|--:|--:|--:|
| Via Thuisbezorgd | 76 | 84 | 100 |
| Via de eigen site en telefoon | 30 | 34 | 28 |
| Totaal | 106 | 118 | 128 |

De actieweek telt 20 extra platformorders ten opzichte van het gemiddelde van de twee eerdere weken. De eigen site en telefoon tellen er samen vier minder. Bij €5 marge via Thuisbezorgd en €6 via de eigen kanalen is dat €100 erbij en €24 eraf. Trek je de fictieve €89 voor TopRank af, dan houd je **€13 minder** over. Alle bedragen zijn excl. btw.

Vergeleken met alleen de eerste week houd je €19 meer over, met alleen de tweede €45 minder. Ook het weer of de openingstijden kunnen verschil maken. Met die aantallen kun je geen bestelling aan een campagne toeschrijven.

Gebruik dit voorbeeld voor campagnes met een [vergoeding per order](https://s3.eu-west-1.amazonaws.com/toprank-notifications/toprank/terms-and-conditions/nl.pdf). [Lees je eigen factuur uit](https://brightkitchen.nl/pos/thuisbezorgd-factuur-naar-excel/) en [bereken welk bod je terugverdient](https://brightkitchen.nl/pos/thuisbezorgd-commissie-berekenen/#toprank).

## Zelf een bezorgdienst opzetten

Bereken [wat je per gerecht overhoudt bij afhalen, zelf bezorgen en platformbezorging](https://brightkitchen.nl/pos/foodcost-berekenen/). Gebruik daarna de [afdrukbare checklist voor je eerste bezorgdienst](https://bright-kitchen-team.github.io/bright-pos/) of [probeer de Bright POS-demo](https://brightkitchen.nl/pos/#demo) zonder installatie.
