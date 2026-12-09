ENTRY_TEXT = "Every night at 3:47 a.m., my black cat climbs onto my chest, stares into my soul like a tiny landlord collecting rent, then steals the warm spot the second I get up."


def main() -> None:
    assert "\n" not in ENTRY_TEXT
    assert len(ENTRY_TEXT) <= 200
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
