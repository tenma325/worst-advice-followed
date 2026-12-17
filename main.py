"""実際に従ってしまった最悪のアドバイスを告白する一文。

助言そのものは金曜に出して月曜に直せという、
一見すると軽快で格好いい職場の格言だった。
ところが従った本人は本番ではなく自分の辞表を
誤って出荷してしまい、月曜が直してくれたのは
コードではなく本人の雇用のほうだったという
落差が笑いの核だ。このプログラムは、その
告白を140字以内の一行に凝縮し、長さと一行で
あることを確かめてから書き出す。助言の軽さと
代償の重さを一読で並べる構成にした。
"""

from pathlib import Path

ENTRY = "My mentor said 'ship it Friday, fix it Monday' — I shipped my resignation by accident and Monday fixed me out of a job."


def advice_cost_label(text: str) -> str:
    """Return a label for what the bad advice actually cost.

    The joke depends on the advice sounding cheap while
    the cost turns out to be a whole job, so this helper
    names that cost when the resignation appears in it.
    """
    if "resignation" in text:
        return "cost-one-job"
    return "cost-unlabelled"


def monday_fix_note(text: str = ENTRY) -> str:
    """Return what Monday ended up fixing in the end.

    The punchline lands because Monday was supposed to
    fix the code and instead fixed the speaker out of
    employment, and this note records that reversal.
    """
    if "fixed me out of a job" in text:
        return "monday-fixed-the-wrong-thing"
    return "monday-fix-pending"


def fits_confession_limit(text: str = ENTRY) -> bool:
    """Return True when the confession fits the brief.

    This bounty allows one line of at most 140
    characters with no lists or second line, so the
    check enforces both the length and the single line.
    """
    return len(text) <= 140 and "\n" not in text


def friday_confidence_note() -> str:
    """Return the confidence the advice sounded like it had.

    The advice sounded fearless on Friday afternoon,
    which is exactly why it was followed without one
    single check, and that confidence is the real trap.
    """
    return "Friday confidence is the most expensive kind."


def main() -> None:
    assert "\n" not in ENTRY
    assert friday_confidence_note().startswith("Friday confidence")
    assert advice_cost_label(ENTRY) == "cost-one-job"
    assert monday_fix_note() == "monday-fixed-the-wrong-thing"
    assert fits_confession_limit()
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {output} ({len(ENTRY)} chars, {advice_cost_label(ENTRY)})")


if __name__ == "__main__":
    main()
