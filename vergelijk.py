#!/usr/bin/env python3
"""Vergelijk de bestelmogelijkheden in de steekproef van 20 december 2026.

Gebruik Python 3.9 of nieuwer, zonder extra pakketten of internet.
    python3 vergelijk.py Amsterdam Rotterdam
    python3 vergelijk.py "Den Haag" Utrecht --csv
    python3 vergelijk.py --wissels
"""
import argparse
import csv
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import sys

BUDGETTEN = (1000, 1250, 1500, 2000, 2500)
BESTAND = Path(__file__).resolve().parent / "data" / "bestelbudget.csv"


def lees(pad):
    plaatsen = {}
    with pad.open(encoding="utf-8-sig", newline="") as bron:
        for rij in csv.DictReader(bron):
            naam = rij["gebied"]
            if naam == "Hele steekproef":
                continue
            bedrag = int(rij["budget_cent"])
            aantal = int(rij["vermeldingen"])
            minimum = int(rij["minimum_past"])
            past = int(rij["inclusief_bezorgkosten_past"])
            buiten = int(rij["boven_budget_door_bezorgkosten"])
            groep = plaatsen.setdefault(naam, {})
            if (
                rij["peildatum"] != "2026-12-20"
                or bedrag in groep
                or aantal <= 0
                or not 0 <= past <= minimum <= aantal
                or minimum - past != buiten
            ):
                raise ValueError(f"Ongeldige rij voor {naam} bij {bedrag} cent.")
            groep[bedrag] = (past, aantal)
    if len(plaatsen) != 45:
        raise ValueError("De steekproef bevat 45 plaatsen.")
    for naam, groep in plaatsen.items():
        if sorted(groep) != list(BUDGETTEN) or len({n for _, n in groep.values()}) != 1:
            raise ValueError(f"Onvolledige reeks voor {naam}.")
        past = [groep[bedrag][0] for bedrag in BUDGETTEN]
        if past != sorted(past):
            raise ValueError(f"Het aantal bij een hoger budget daalt in {naam}.")
    return plaatsen


def verschil(plaatsen, a, b, bedrag):
    # Pas afronden bij de weergave. Een verschil van 0,0 kan een kleine afwijking zijn.
    return Fraction(*plaatsen[a][bedrag]) - Fraction(*plaatsen[b][bedrag])


def wissels(plaatsen):
    for a, b in combinations(sorted(plaatsen), 2):
        laag = verschil(plaatsen, a, b, 1000)
        hoog = verschil(plaatsen, a, b, 1500)
        # Alleen een strikte omkering telt. Een gelijke stand is geen wissel.
        if laag * hoog < 0:
            yield (a, b) if laag > 0 else (b, a)


def getal(x, teken=False):
    waarde = format(100 * float(x), "+.1f" if teken else ".1f")
    return waarde.replace(".", ",")


def main():
    parser = argparse.ArgumentParser(description="Welk aandeel past inclusief bezorging?")
    parser.add_argument("plaats", nargs="*", help="Twee plaatsnamen, bijvoorbeeld Amsterdam Rotterdam")
    parser.add_argument("--csv", action="store_true", help="Geef de vergelijking als CSV")
    parser.add_argument("--wissels", action="store_true", help="Welke paren wisselen van volgorde bij € 10 en € 15?")
    args = parser.parse_args()
    if args.wissels and args.plaats or len(args.plaats) not in (0, 2):
        parser.error("Geef twee plaatsen op of gebruik --wissels zonder plaatsnamen.")
    try:
        plaatsen = lees(BESTAND)
    except (OSError, KeyError, ValueError, csv.Error) as fout:
        parser.error(f"Controleer data/bestelbudget.csv. {fout}")
    schrijver = csv.writer(sys.stdout, delimiter=";", lineterminator="\n")
    if args.wissels:
        paren = list(wissels(plaatsen))
        if args.csv:
            schrijver.writerow(["groter_aandeel_bij_10_euro", "groter_aandeel_bij_15_euro"])
            schrijver.writerows(paren)
        else:
            print(f"{len(paren)} van de 990 paren wisselen van volgorde.")
            print("Groter aandeel bij € 10 → groter aandeel bij € 15")
            for klein, groot in paren:
                print(f"{klein} → {groot}")
        return
    namen = {naam.casefold(): naam for naam in plaatsen}
    try:
        a, b = [namen[naam.strip().casefold()] for naam in (args.plaats or ["Amsterdam", "Rotterdam"])]
    except KeyError:
        parser.error("Kies uit " + ", ".join(sorted(plaatsen)) + ".")
    if a == b:
        parser.error("Kies twee verschillende plaatsen.")
    if args.csv:
        schrijver.writerow(["budget_cent", "plaats_a", "past_a", "totaal_a", "plaats_b", "past_b",
                            "totaal_b", "a_min_b_procentpunt"])
    else:
        print("Minimum plus bezorgkosten • 20 december 2026")
        print(f"Budget     {a:<23} {b:<23} Verschil A − B")
    for bedrag in BUDGETTEN:
        x, y = plaatsen[a][bedrag], plaatsen[b][bedrag]
        delta = getal(verschil(plaatsen, a, b, bedrag), True)
        if args.csv:
            schrijver.writerow([bedrag, a, *x, b, *y, delta])
        else:
            def regel(paar):
                return f"{paar[0]}/{paar[1]} ({getal(Fraction(*paar))}%)"
            euro = f"{bedrag / 100:.2f}".replace(".", ",")
            print(f"€ {euro:<8} {regel(x):<23} {regel(y):<23} {delta} procentpunt")


if __name__ == "__main__":
    main()
