"""python evals/phrases_run.py: how well the rules alone understand everyday replies."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
sys.path.insert(0, str(Path(__file__).parent))
import app  # noqa: E402
from phrases import DENY, HELD_DENY, HELD_NOT, MIXED, NOT_DENY, split  # noqa: E402


def asked(lang, group, reply):
    c = app.Checkup(lang)
    c.hear(reply, c.text["questions"][group])
    return c


def main():
    bad = []
    for name, sets, want in (("denials understood", DENY, True), ("non-denials NOT taken as fine", NOT_DENY, False),
                             ("held out: denials", HELD_DENY, True), ("held out: non-denials", HELD_NOT, False)):
        for lang, block in sets.items():
            wrong = [p for p in split(block) if (asked(lang, "head", p).groups["head"] == "ok") != want]
            n = len(split(block))
            print(f"{name:<32} {lang}  {n - len(wrong)}/{n}" + ("   missed: " + " | ".join(wrong) if wrong else ""))
            bad += [] if want else wrong
    wrong = []
    for group, reply, fine, complaint in MIXED:
        c = asked("hi" if any("ऀ" <= ch <= "ॿ" for ch in reply) else "en", group, reply)
        if c.clear != fine or bool(c.concerns) != complaint:
            wrong.append(f"{reply} -> {sorted(c.clear)} {list(c.concerns)}")
    print(f"{'mixed replies':<32}     {len(MIXED) - len(wrong)}/{len(MIXED)}" + "".join("\n     " + w for w in wrong))
    sys.exit(1 if bad else 0)  # taking a non-answer as "fine" is the failure that matters


if __name__ == "__main__":
    main()
