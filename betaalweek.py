"""Reproduceer uitsluitend de zeven fictieve dagtotalen van Bright POS."""
import csv
from pathlib import Path
import re

BESTAND = Path(__file__).with_name("data") / "betaalweek.csv"
DAGEN = ("Zondag", "Maandag", "Dinsdag", "Woensdag", "Donderdag", "Vrijdag", "Zaterdag")
INHOUDING = 2190  # cent, van de fictieve specificatie, inclusief btw


def centen(waarde):
    if not re.fullmatch(r"[0-9]{1,6},[0-9]{2}", waarde):
        raise ValueError("Verwacht een bedrag met twee decimalen")
    return int(waarde.replace(",", ""))


def euro(bedrag):
    return f"€ {bedrag // 100},{bedrag % 100:02d}"


def weekcontrole(regels):
    """Tel betaalde bestellingen en geldstromen. Controleer ook elke dag apart."""
    orders = omzet = service = betaald = 0
    if len(regels) != len(DAGEN):
        raise ValueError("Verwacht één week van zondag t/m zaterdag")
    for dag, rij in zip(DAGEN, regels):
        if len(rij) != 5 or rij[0] != dag or not re.fullmatch(r"[0-9]{1,4}", rij[1]):
            raise ValueError("Controleer de regel voor " + dag.lower())
        aantal = int(rij[1])
        restaurant, bijdrage, gast = map(centen, rij[2:])
        if restaurant + bijdrage != gast or bijdrage != 50 * aantal:
            raise ValueError("Controleer de oefenbedragen voor " + dag.lower())
        orders += aantal
        omzet += restaurant
        service += bijdrage
        betaald += gast
    return orders, omzet, service, betaald, omzet - INHOUDING


if __name__ == "__main__":
    with BESTAND.open(encoding="utf-8-sig", newline="") as bestand:
        lezer = csv.reader(bestand, delimiter=";")
        next(lezer)  # kolomkoppen
        resultaat = weekcontrole(list(lezer))
    if resultaat != (37, 96200, 1850, 98050, 94010):
        raise ValueError("De uitkomst wijkt af van de oefening")
    orders, omzet, service, betaald, bank = resultaat
    print(f"{orders} oefenorders. Gasten betaalden {euro(betaald)}.")
    print(f"Naar Sitedish ging {euro(service)}. Voor de zaak blijft {euro(omzet)} over.")
    print(f"Na de inhouding van {euro(INHOUDING)} krijg je {euro(bank)} op de bank.")
