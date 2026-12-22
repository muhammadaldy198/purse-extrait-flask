# SPDX-License-Identifier: MIT
import os

# Purse Extrait Gold: small-bottle high-load class. One 15g spray:
# 3.75g fragrance oils (25%, 75 drops) + 11.25g perfumer's alcohol.
RECIPE = (
    "Purse Extrait Gold, a J'adore-inspired extrait for one small "
    "15g spray bottle: 3.75g fragrance oils (25%, 75 drops) in "
    "11.25g perfumer's alcohol, one spray lasts 6-8 hours. Count "
    "drops into the bottle base first: musk 6, vanilla 6, cedar 3, "
    "blackberry 3; then heart: jasmine 9, lily-of-the-valley 3, "
    "tuberose 3, freesia 3, rose 9, orchid 3, plum 3, violet 3; "
    "then top last: pear 9, melon 3, magnolia 3, peach 3, mandarin "
    "3, bergamot 3. Pour in the alcohol slowly, cap, shake 30 "
    "seconds. Seal cool and dark 28 days, shaking weekly; "
    "paper-test day 7 and 21, chill overnight and coffee-filter if "
    "cloudy, label with the date. Pear opens rich, jasmine-rose "
    "blooms deep, plum-blackberry melts into musk-vanilla-cedar. "
    "Patch test a spray on your inner forearm, wait 24 hours, skip "
    "broken skin, wash off if it itches or reddens."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
