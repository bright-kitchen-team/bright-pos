# Je eigen inkooplijst per leverancier

[Maak een gratis inkooplijst](https://brightkitchen.nl/pos/inkooplijst-maken/) of kies hieronder je werkwijze. Voor de telling is geen login nodig. De voorbeelden bevatten fictieve aantallen. Het zijn geen aanbiedingen van de genoemde leveranciers.

| Keuken | Direct openen | Op papier | In Excel | In de tool |
| --- | --- | --- | --- | --- |
| Snackbar | [Voorbeeld](https://brightkitchen.nl/pos/inkooplijst-maken/#snackbar) | [Telblad](https://brightkitchen.nl/pos/inkooplijst-maken/telblad-snackbar.pdf) | [CSV](Snackbar.csv) | [JSON](Snackbar.json) |
| Pizzeria | [Voorbeeld](https://brightkitchen.nl/pos/inkooplijst-maken/#pizza) | [Telblad](https://brightkitchen.nl/pos/inkooplijst-maken/telblad-pizzeria.pdf) | [CSV](Pizzeria.csv) | [JSON](Pizzeria.json) |
| Lunchroom | [Voorbeeld](https://brightkitchen.nl/pos/inkooplijst-maken/#lunch) | [Telblad](https://brightkitchen.nl/pos/inkooplijst-maken/telblad-lunchroom.pdf) | [CSV](Lunchroom.csv) | [JSON](Lunchroom.json) |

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
