"""Beginner kitchen-table perfume inspired by Santal 33's known notes."""

import os

ENTRY = (
    "Santal 33 at home, 100g batch: 78g perfumer's alcohol, 6g sandalwood oil, "
    "4g cedarwood oil, 3g ambroxan (10% in DPG), 2.5g cardamom oil, 2g iris "
    "butter, 1.5g violet leaf absolute, 1.5g papyrus oil, 1.5g leather accord. "
    "Add the heavy oils first, stir in the alcohol, then the cardamom last so "
    "the spice stays bright. Seal in a dark glass bottle, shake gently once a "
    "day, and macerate 3 weeks in a cool cupboard; it smells harsh in week one "
    "and turns creamy, woody and leathery by week three. Decant, rest 48 hours, "
    "then wear. Safety first: patch-test on your inner elbow, wait 24 hours before "
    "wearing; stop if it itches or reddens, keep away from eyes and broken skin, "
    "and never use undiluted essential oils on skin."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
