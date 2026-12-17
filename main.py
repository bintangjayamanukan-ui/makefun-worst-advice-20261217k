"""Write the one-line entry for the make.fun worst-advice bounty."""

import os

# The joke needs three beats in one breath: the bad advice, me obeying it
# far too literally, and the humiliating price. The IKEA draft only had
# two beats and no real cost, so the confession below replaces it.
ADVICE = "'Text her again, persistence is romantic,' said my friend"
CONSEQUENCE = "I sent nine, got blocked, and she now dates the guy who texted once."
ENTRY = f"{ADVICE} — {CONSEQUENCE}"


def check_entry(text: str) -> str:
    """Refuse to ship anything the one-line gate would reject."""
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    if "\n" in text or not text.strip():
        raise ValueError("entry must be a single non-empty line")
    return text


def main() -> None:
    entry = check_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
