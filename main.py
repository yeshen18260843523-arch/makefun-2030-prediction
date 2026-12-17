"""A pocket-sized prophecy for the Funniest 2030 Prediction contest.

The gag imagines bathroom gadgets and footwear becoming diligent
little assistants by 2030, while the human owner remains gloriously
unchanged and still blanks on why they entered a room.
"""

from pathlib import Path

TOOTHBRUSH_ERA_PREDICTION = (
    "In 2030, my toothbrush will book my dentist, my shoes will "
    "count my steps, and I'll still walk into a room and forget why."
)

ROOM_FORGETFULNESS_LIMIT = 160
OUTPUT_DIRECTORY = Path("/output")
OUTPUT_FILENAME = "entry.txt"


def inspect_prediction_for_flaws(candidate_text):
    """Check the one-liner against every contest-shaped constraint."""
    if "\n" in candidate_text or "\r" in candidate_text:
        raise ValueError("prediction must stay on a single line")
    if len(candidate_text) > ROOM_FORGETFULNESS_LIMIT:
        raise ValueError(
            f"prediction is {len(candidate_text)} chars, "
            f"over the {ROOM_FORGETFULNESS_LIMIT}-char ceiling"
        )
    if "2030" not in candidate_text:
        raise ValueError("prediction must name the year 2030")
    if "toothbrush" not in candidate_text:
        raise ValueError("the overachieving toothbrush is missing")
    if not candidate_text.startswith("In 2030,"):
        raise ValueError("prediction must open with 'In 2030,'")
    if "dentist" not in candidate_text:
        raise ValueError("the booked dentist appointment is missing")
    if not candidate_text.endswith("forget why."):
        raise ValueError("prediction must land on 'forget why.'")
    if candidate_text != candidate_text.strip():
        raise ValueError("no leading or trailing whitespace allowed")
    if "  " in candidate_text:
        raise ValueError("double whitespace found between words")
    return candidate_text


def deliver_toothbrush_prophecy():
    """Validate the line, persist it, and announce it on stdout."""
    polished_line = inspect_prediction_for_flaws(TOOTHBRUSH_ERA_PREDICTION)
    payload = polished_line + "\n"
    try:
        OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
        (OUTPUT_DIRECTORY / OUTPUT_FILENAME).write_text(
            payload, encoding="utf-8"
        )
    except OSError:
        beside_script = Path(__file__).resolve().parent / OUTPUT_FILENAME
        beside_script.write_text(payload, encoding="utf-8")
    print(polished_line)
    print(f"({len(polished_line)} characters)")


if __name__ == "__main__":
    deliver_toothbrush_prophecy()
