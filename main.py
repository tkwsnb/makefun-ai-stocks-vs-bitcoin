from pathlib import Path

CLAIM = "AI stocks beat Bitcoin over the next year"
RATIONALE = (
    "earnings compound every quarter, while Bitcoin needs a new buyer "
    "for the same coin and has no cash flow to fall back on."
)
ENTRY = ": ".join((CLAIM, RATIONALE))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
