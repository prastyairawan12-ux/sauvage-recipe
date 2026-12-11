import os

TEXT = "Sauvage, at home (a home blend, 30 ml): gather bergamot oil from Calabria, Sichuan pepper oil, lavender oil, star anise oil, ambroxan crystals, vanilla absolute, plus perfumer's alcohol. Start with 24 ml alcohol in a glass bottle. Add 9 drops bergamot first, then 2 drops Sichuan pepper, 6 drops lavender, and 3 drops star anise. Dissolve a pinch of ambroxan in a little warm alcohol and pour it in, then add 4 drops vanilla absolute. Seal the bottle and rest it in a dark cupboard for 3 weeks, swirling it every few days. Dilute with alcohol to 30 ml for an eau de toilette strength, then filter and bottle it. Safety first: test a drop on your inner arm, never blend near an open flame, work with the window open, and keep the finished scent away from heat and light. This is an homage, not the original."

OUTPUT = "/output/entry.txt"


def main():
    assert 1 <= len(TEXT) <= 1000, "text outside the 1-1000 char gate"
    data = TEXT + "\n"
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(data)
    os.chmod(OUTPUT, 0o644)
    with open(OUTPUT, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    assert back == data, "entry.txt does not match the expected text"
    os.chmod(OUTPUT, 0o644)


if __name__ == "__main__":
    main()
