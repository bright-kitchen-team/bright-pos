"""Controleer afhaalbonnen voor één iDEAL- of Wero-betaling per order.

Alle geldbedragen zijn eurocenten. Zie README.md voor bron en rekenbasis.
Met --csv schrijf je de twaalf voorbeeldregels naar de standaarduitvoer.
"""

import argparse
import csv
import sys
from pathlib import Path


def scenarios():
    """Bereken de omzet per bon en het verschil over 30 dagen."""
    sitedish_menu = 2000
    sitedish_guest = sitedish_menu + 50
    sitedish_net = sitedish_guest - 50 - 30
    subscription = 30 * 100
    for basis in ("eindprijs", "menuprijs"):
        menu = sitedish_guest - 59 if basis == "eindprijs" else sitedish_menu
        guest = menu + 59
        net = guest - 29 - 32
        for orders in (100, 500, 1000):
            for keep in (False, True):
                previous = orders * sitedish_net - subscription
                after = orders * net - (subscription if keep else 0)
                yield {
                    "gelijk": basis,
                    "orders_30_dagen": orders,
                    "sitedish_loopt_door": "ja" if keep else "nee",
                    "gast_sitedish_cent": sitedish_guest,
                    "gast_bright_pos_cent": guest,
                    "gerechten_bright_pos_cent": menu,
                    "per_bon_sitedish_cent": sitedish_net,
                    "per_bon_bright_pos_cent": net,
                    "sitedish_30_dagen_cent": previous,
                    "na_overstap_30_dagen_cent": after,
                    "ruimte_voor_extras_cent": after - previous,
                    "verschil_na_130_euro_extras_cent": after - previous - 13000,
                }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", action="store_true", help="Toon de CSV op het scherm")
    args = parser.parse_args()
    rows = list(scenarios())
    if args.csv:
        writer = csv.DictWriter(sys.stdout, fieldnames=list(rows[0]), delimiter=";", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
        return
    path = Path(__file__).with_name("data") / "afhaalbonnen.csv"
    with path.open(encoding="utf-8-sig", newline="") as src:
        actual = list(csv.reader(src, delimiter=";"))
    expected = [list(rows[0])] + [list(map(str, row.values())) for row in rows]
    if actual != expected:
        raise SystemExit("Verschil aangetroffen. Vergelijk je bestand met python3 afhaalbonnen.py --csv")
    print(f"Alle {len(rows)} afhaalvoorbeelden kloppen.")


if __name__ == "__main__":
    main()
