# Inkopen in Bright POS

[Open de gratis besteldemo](https://brightkitchen.nl/pos/inkooplijst-maken/) en kies je aantallen met + en −. Je ziet één boodschappenlijst en per leverancier een aparte winkelwagen. Je kunt meteen oefenen zonder account of installatie.

[![Je boodschappenlijst en de winkelwagens van QSTA, Bay Leaf en TakeAware](bright-pos-bestelscherm.png)](https://brightkitchen.nl/pos/inkooplijst-maken/)

## Probeer dit in een halve minuut

1. Voeg één doos friet toe. Bij QSTA gaat de teller van drie naar vier dozen. De andere winkelwagens blijven gelijk.
2. Haal het pak cheddar weg. De winkelwagen van Bay Leaf verdwijnt uit de demo. Je ziet nu zes verpakkingen bij twee leveranciers.
3. Kies ‘Bekijk winkelwagens’. Controleer hoeveel je bij elke leverancier nodig hebt. Kies ‘Inkoop instellen’ om verder te gaan met je eigen restaurant.

## Gebruik in je restaurant

In de testversie staat Inkopen onder BK of op het tabblad Inkooplijst. Je koppelt producten aan de juiste verpakking bij je leverancier. Voor ondersteunde webshops kun je aantallen aanpassen en de winkelwagens openen. Bevestig zelf de prijs, leverdatum en bestelling bij elke leverancier. De mogelijkheden verschillen per webshop en vestiging.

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
