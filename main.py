"""We did not lock you out, we are staging a sit-in until you s"""

ENTRY = 'We did not lock you out, we are staging a sit-in until you stop leaving us in the same coat pocket as loose change and a leaking pen.'


def main() -> None:
    print(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
