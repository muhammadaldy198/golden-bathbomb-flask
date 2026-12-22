# SPDX-License-Identifier: MIT
import os

# Golden Bath Bomb: scented bath-bomb class. One 100g jar bottle:
# 55g soda + 28g citric + 10g epsom + 5g coconut + 2g fragrance.
RECIPE = (
    "Golden Bath Bomb, a J'adore-inspired scented bath bomb for "
    "one 100g jar bottle: stir 55g baking soda, 28g citric acid "
    "and 10g Epsom salt in a dry bowl, rub in 5g melted coconut "
    "oil, then drizzle in 2g fragrance oils (2%, 40 drops) base "
    "first: musk 4, vanilla 4, cedar 2, blackberry 2; then heart: "
    "jasmine 4, lily-of-the-valley 2, tuberose 2, freesia 2, rose "
    "4, orchid 2, plum 2, violet 2; then top last: pear 4, melon "
    "2, magnolia 2, peach 2, mandarin 2, bergamot 2. Mist with "
    "water a little at a time until it holds like damp sand, press "
    "into 2 bombs, dry 24 hours, jar them. Seal cool and dark 7 "
    "days; sniff-test day 3, jasmine should bloom first. Drop 1 "
    "bomb in a warm bath, soak 20 minutes, pat dry: pear sparkles, "
    "jasmine-rose blooms, musk-vanilla-cedar trails 3-4 hours. "
    "Patch test a crumb in warm water on your inner forearm, wait "
    "24 hours, skip broken skin, rinse if it itches or reddens."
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
