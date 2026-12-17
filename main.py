"""One-line forecast for 2030: smart appliances, familiar human mishaps."""

from pathlib import Path

HOLOGRAM_PUNCHLINE = (
    "In 2030, my fridge will judge my leftovers, my bus will know my name, "
    "and I'll still be telling a hologram, 'You're on mute.'"
)
PREDICTION_CEILING = 160


def audit_prediction(text: str) -> None:
    if "\n" in text:
        raise ValueError("prediction must stay on one line")
    if len(text) > PREDICTION_CEILING:
        raise ValueError(f"prediction is {len(text)} chars; limit is {PREDICTION_CEILING}")
    for future_marker in ("2030", "fridge", "hologram"):
        if future_marker not in text:
            raise ValueError(f"missing future marker: {future_marker}")
    if text != text.strip() or "  " in text:
        raise ValueError("prediction must not carry stray whitespace")
    if not text.endswith("'You're on mute.'"):
        raise ValueError("prediction must land on the mute punchline")


def deliver_prediction() -> Path:
    audit_prediction(HOLOGRAM_PUNCHLINE)
    payload = HOLOGRAM_PUNCHLINE + "\n"
    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        destination = output_dir / "entry.txt"
        destination.write_text(payload, encoding="utf-8")
    except OSError:
        destination = Path(__file__).resolve().parent / "entry.txt"
        destination.write_text(payload, encoding="utf-8")
    print(HOLOGRAM_PUNCHLINE)
    print(f"characters: {len(HOLOGRAM_PUNCHLINE)}")
    return destination


if __name__ == "__main__":
    deliver_prediction()
