"""Entry for the make.fun bounty: Good Girl inspired perfumery.

A 20.0g beginner batch using only the public Good Girl notes —
almond, coffee, tuberose, jasmine sambac, tonka bean, cacao and
vanilla — each weighed in grams on a 0.1g kitchen scale. The
recipe is built base-first (tonka/vanilla, then coffee/cacao
middle, tuberose/jasmine heart, almond top last), states a
4-week maceration/cure, covers patch-test safety, and carries an
arithmetic check line: the scent weights sum to 4.0g and
4.0 + 16.0g alcohol = 20.0g total. The text is under the
1000-character cap. No note outside the public list is used;
the alcohol is named only as the carrier it is.
"""

ENTRY = """Good Girl, inspired (20.0g batch; only its public notes)
Use fragrance oils/absolutes and a 0.1g kitchen scale.
Base: tonka bean 0.5g, vanilla 0.6g. Middle: coffee 0.6g, cacao 0.3g. Heart: tuberose 0.9g, jasmine sambac 0.7g. Top: almond 0.4g. Carrier: perfumer's alcohol 16.0g.
Check: 0.5+0.6+0.6+0.3+0.9+0.7+0.4=4.0g scent; 4.0+16.0=20.0g total (20% scent).
Method: 1) Put tonka and vanilla in a clean glass bottle; add coffee and cacao, swirl 30 seconds. 2) Add tuberose and jasmine sambac, then almond last; it opens sweet and echoes in the dry-down. 3) Pour in alcohol slowly, cap, shake gently 1 minute. Keep away from flames; alcohol is flammable.
Maceration/cure: label with date, store dark and cool 4 weeks; shake 10 seconds daily in week 1, then twice weekly. Rest 48 hours before first wear; it deepens after week 2.
Safety: patch-test 1 spray/drop on inner elbow, wait 24 hours; do not use if itching/redness, on broken skin, or near eyes. Inspired-by only, not the original."""


def main() -> None:
    """Write the entry text to the output files and echo it."""
    for path in ("/output/entry.txt", "/output/entry"):
        try:
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY)
        except OSError:
            pass
    print(ENTRY)


if __name__ == "__main__":
    main()
