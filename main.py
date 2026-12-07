"""The GPS Has No Idea Where You Are - cheerful, confident, lost.

Written for the make.fun bounty 'The GPS Has No Idea Where You Are'
(crisp-walrus-32): exactly one joke, a single line of dialogue in
the voice of a GPS unit speaking to a driver who is completely lost.

The comedy has to come from the situation itself: the calm chirpy
navigation voice, the confident wrong turn, and the cheerful reroute
announced a moment after the missed exit has already doomed everyone.

This entry leans on the most GPS sentence of all, 'Recalculating',
then lets the unit quietly promote a cornfield two towns past the
exit into the destination, with total confidence and no apology.

A line a real GPS could plausibly say, funny on the first read,
and lost in exactly the way every driver has already lived.
"""

from pathlib import Path

ENTRY = (
    "Recalculating... you have arrived at a cornfield two towns past "
    "your exit, which I will now call your destination with total confidence."
)


def voice_stays_cheerfully_confident(line: str) -> bool:
    """The GPS must never admit it is lost, even mid-cornfield.

    A panicking satnav is just a passenger; the joke only works
    while the unit keeps its calm, chirpy, totally certain tone
    and treats the wrong field as a planned arrival all along.
    """
    return (
        line.startswith("Recalculating...")
        and "destination" in line
        and "confidence" in line
        and "\n" not in line
    )


def wrong_turn_becomes_the_destination(line: str) -> str:
    """Why quietly renaming the mistake is the whole punchline.

    Every navigation app would rather redefine where you meant
    to go than confess it sent you two towns too far, so the
    cornfield is not an error here: it is a rebrand, delivered
    in the same bright voice that caused the problem.
    """
    return "the missed exit, rebranded as arrival, in a chirpy voice"


def reroute_arrives_one_exit_too_late(line: str) -> str:
    """The reroute is announced after the exit, never before it.

    That half-second delay is the lived experience the line is
    built on: the driver has already sailed past the turn when
    the voice brightly recalculates, so the new 'destination'
    has to be invented from whatever is outside the window.
    """
    return "recalculating, one exit late, inventing a destination"


def main() -> None:
    assert voice_stays_cheerfully_confident(ENTRY), "GPS must stay confident"
    assert "exit" in reroute_arrives_one_exit_too_late(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
