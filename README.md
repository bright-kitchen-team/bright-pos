# Wat kost bezorgen in Nederland?

Op 20 december 2026 vergeleek Bright Kitchen 13.443 vermeldingen op Thuisbezorgd.nl. De mediane bezorgkosten waren **€ 1,79**. Het mediane minimum bestelbedrag was **€ 10,95**.

Bij **€ 12,50** aan eten en drinken haal je bij 7.927 vermeldingen het bestelminimum (59,0%). Bij **€ 15** zijn dat er 10.891 (81,0%). De bezorgkosten tellen hierbij niet mee.

[Vergelijk je eigen plaats](https://brightkitchen.nl/pos/bezorgkosten-vergelijken/) · [Download de twee pagina’s met alle plaatsen (pdf)](https://brightkitchen.nl/pos/bezorgkosten-vergelijken/bezorgkosten-nederland-2026-12-20.pdf)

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

## De bestanden gebruiken

| Bestand | Inhoud |
|:--|:--|
| [plaatsen.csv](data/plaatsen.csv) | 45 plaatsen met elk minstens 50 vermeldingen, samen 8.945 vermeldingen |
| [steekproef.csv](data/steekproef.csv) | Eén totaal voor alle 13.443 vermeldingen, inclusief de 45 plaatsen en 4.498 vermeldingen elders |
| [datapackage.json](datapackage.json) | Bronnen, veldnamen, eenheden, gegevenstypen en controlesommen |

Gebruik de aparte totaalrij voor de hele steekproef. Tel die nooit op bij de plaatsen. De csv-bestanden gebruiken UTF-8 en een komma als scheidingsteken. Alle bedragen staan in **eurocenten**. Voor Excel vind je op de [onderzoekspagina](https://brightkitchen.nl/pos/bezorgkosten-vergelijken/#methode) ook bestanden met bedragen in euro’s en een decimale komma.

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

## Wat is er gemeten?

Bright Kitchen gebruikte de laatste meting van die zondag per meetpunt. Voor elke vermelding telde één vooraf gekozen meetpunt op hoogstens 950 meter hemelsbreed. De steekproef omvat 1.714 meetpunten. Plaats en postcode moesten bekend zijn, beide tarieven geldig en het minimum positief. Vermeldingen die expliciet buiten het bezorggebied vielen zijn weggelaten.

De plaats is die van de aanbieder. Eén keuken kan meerdere merken aanbieden en er kunnen winkels tussen zitten. Elke vermelding telt één keer, ongeacht het aantal bestellingen. De steekproef is een momentopname. We hebben de actuele beschikbaarheid, servicekosten en eindprijs bij het afrekenen niet gecontroleerd. De cijfers zeggen niets over het aantal bestellingen dat een wijziging in je minimum oplevert.

**Bron**  
Bright Kitchen, [Bezorgkosten en minimum bestelbedrag in Nederland, 20 december 2026](https://brightkitchen.nl/pos/bezorgkosten-vergelijken/#methode). Vermeld bij het delen ook de peildatum, het gebied en het aantal vermeldingen.

## Zelf een bezorgdienst opzetten

Bereken [wat je per gerecht overhoudt bij afhalen, zelf bezorgen en platformbezorging](https://brightkitchen.nl/pos/foodcost-berekenen/). Gebruik daarna de [afdrukbare checklist voor je eerste bezorgdienst](https://bright-kitchen-team.github.io/bright-pos/) of [probeer de Bright POS-demo](https://brightkitchen.nl/pos/#demo) zonder installatie.
