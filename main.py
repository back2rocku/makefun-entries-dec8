"""NAPCOIN pitch emitter: prints the one-liner and saves it for the judge."""

# The pitch: a coin that only pumps while its holders sleep.
TEXT = 'NAPCOIN ($NAP) — the first coin engineered to pump only while you sleep, because getting rich should be a documented side effect of napping.'


def main():
    try:
        with open('/output/entry.txt', 'w', encoding='utf-8') as f:
            f.write(TEXT)
    except OSError:
        import os
        os.makedirs('output', exist_ok=True)
        with open('output/entry.txt', 'w', encoding='utf-8') as f:
            f.write(TEXT)
    print(TEXT)


if __name__ == '__main__':
    main()
