# Inkopen in Bright POS

[Open de gratis besteldemo](https://brightkitchen.nl/pos/inkooplijst-maken/) en kies je aantallen met + en −. Je ziet één boodschappenlijst en per leverancier een aparte winkelwagen. Je kunt meteen oefenen zonder account of installatie.

[![Je boodschappenlijst en de winkelwagens van QSTA, Bay Leaf en TakeAware](bright-pos-bestelscherm.png)](https://brightkitchen.nl/pos/inkooplijst-maken/)

## Probeer het met de zes verpakkingen hierboven

1. Voeg één doos friet toe. Bij QSTA gaat de teller van drie naar vier dozen. De andere winkelwagens blijven gelijk.
2. Haal het pak cheddar weg. De winkelwagen van Bay Leaf verdwijnt uit de demo. Je ziet nu zes verpakkingen bij twee leveranciers.
3. Kies ‘Bekijk winkelwagens’. Controleer hoeveel je bij elke leverancier nodig hebt. Kies ‘Inkoop instellen’ om verder te gaan met je eigen restaurant.

## Oefen met de lijst uit de film

[De film van 30 seconden](https://brightkitchen.nl/pos/demo/inkopen/) begint met zes verpakkingen. De kok neemt een extra doos friet, een extra pak cheddar en één pak bakjes minder. [Open die zeven verpakkingen](https://brightkitchen.nl/pos/inkooplijst-maken/#uit-de-video). Voeg nu zelf een doos friet toe. Bij QSTA staan vijf dozen, bij Bay Leaf twee pakken en bij TakeAware één pak. Je kunt de aantallen terugzetten met **−**.

## Je leveranciers instellen

1. Kies **Inkoop instellen** in de demo en meld je aan bij Bright POS. Kies de vestiging waarvoor je inkoopt.
2. Kies je webshops bij **Mijn leveranciers**. Open ze één voor één en gebruik het account van die vestiging bij de leverancier. Houd Bright POS open. De keuzes op de webpagina zijn tijdelijk.
3. Heb je toegang tot de testversie? Ga in Bright POS naar **BK → Inkopen**. Werk je met een merk, ga dan via **BK → Inkooplijst → Inkopen**.
4. Koppel elk product aan het juiste artikel en de juiste verpakkingsgrootte. Controleer je bezorgaccount, vestiging en leverdatum. De mogelijkheden verschillen per leverancier.
5. Bij ondersteunde webshops werk je de aantallen bij vanuit de POS. Open de winkelwagens en controleer per leverancier de prijs, hoeveelheid en bezorgdag. Je bevestigt en betaalt in de webshop van die leverancier.

De openbare demo gebruikt voorbeeldproducten en fictieve verpakkingen. Hij plaatst geen bestelling.

## Beginnen met je voorraad

Open ‘Voorraad tellen of je eigen inkooplijst openen’ onder de besteldemo. Vul je eigen gegevens in of pas een voorbeeld aan.

| Keuken | Voorbeeldbestand | Lijstbestand |
| --- | --- | --- |
| Snackbar | [CSV](Snackbar.csv) | [JSON](Snackbar.json) |
| Pizzeria | [CSV](Pizzeria.csv) | [JSON](Pizzeria.json) |
| Lunchroom | [CSV](Lunchroom.csv) | [JSON](Lunchroom.json) |

1. Wijzig de leverancier, artikelnaam, verpakking en het doel per artikel. Bij ‘Nodig’ vul je in wat je in totaal wilt hebben.
2. Tel de voorraad. Vul bij een lege bak 0 in. Kies voor een nieuwe ronde ‘Tellen per plek’. In de tool loop je langs de diepvries, koeling, droge voorraad en overige artikelen.
3. De bestellijst toont alleen de tekorten. Deel een tekort door de inhoud van een verpakking en rond naar boven af. Een overschot levert geen bestelling op.
4. Controleer prijzen, leverdag en minimale afname. Je rondt je bestelling bij de leverancier zelf af. Sla de lijst op voor je volgende dienst via ‘Opslaan’. Op een gedeeld apparaat kunnen anderen je downloads zien.

## Een bestand openen

Klik op ‘Opgeslagen lijst openen’, controleer de voorvertoning en kies ‘Deze lijst openen’. Bij ‘Opnieuw tellen’ blijven je artikelen en doelen behouden en maak je de actuele voorraad leeg.

Een CSV heeft de acht onderstaande kolommen in deze volgorde. Gebruik UTF-8 en een puntkomma. In de voorbeelden staan daarna drie uitkomsten voor de vorige telling. Je mag deze laatste drie samen weglaten. De tool berekent ze opnieuw uit de eerste acht velden.

| Kolom | JSON-veld | Voorbeeld CSV | Betekenis |
| --- | --- | --- | --- |
| Artikel | `name` | Mozzarella | Naam die de keuken gebruikt |
| Leverancier | `supplier` | Pizza Store | Alleen een naam |
| Bewaarplek | `area` | Koeling | Diepvries, Koeling, Droog of Overig |
| Eenheid | `unit` | kg | kg, liter of stuks |
| Verpakking | `box` | zak | doos, zak, krat, pak, fles, rol, emmer of stuk |
| Inhoud | `pack` | 2,5 | Hoeveelheid per verpakking |
| In huis | `have` | 1,5 | De getelde voorraad |
| Nodig | `need` | 6 | De totale gewenste voorraad |

Het JSON-bestand gebruikt `format` met waarde `bright-pos-inkooplijst`, het getal `1` voor `version` en een lijst `items`. De acht velden in elk artikel zijn tekst, ook getallen. De codes voor de bewaarplekken zijn `freezer`, `fridge`, `dry` en `other`. De eenheid is `kg`, `l` of `st`. Voor stuks gebruik je hele getallen. Bij liters en kilo’s kun je drie decimalen gebruiken.

Een lijst bevat 1 tot 150 artikelen en past in 192 KiB. Gebruik maximaal 80 tekens per naam en begin met een letter of cijfer. Sla geen inloggegevens, leverancierslinks, klantgegevens of betaalgegevens op. Deel je eigen lijst alleen met het juiste team.
