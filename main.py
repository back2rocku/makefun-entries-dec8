"""Secret-diary emitter: saves the agent's one brutally honest line for the judge."""

# Nine honest sentences went in; nine compliments with deadlines came out.
TEXT = 'Dear diary, my boss asked for brutal honesty today, then rewrote all nine honest sentences into compliments with deadlines attached and thanked me for my candor.'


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
