"""Blind the answers for a judge, then score its marks.

    python evals/live/judge.py packet <results folder>   writes judge/packet.md and the hidden judge/key.json
    python evals/live/judge.py score  <results folder>   reads judge/marks.json and prints the table

marks.json is {"<answer id>": {"<fact number>": "<exact words from the answer, or empty if missed>"}}. A quote that is
not in the answer word for word counts as missed, so the judge cannot credit what was not written.
"""
import json, pathlib, random, re, statistics, sys

HERE = pathlib.Path(__file__).resolve().parent
squash = lambda text: re.sub(r"[\s*_`]+", " ", text).strip().lower()


def packet(out):
    suite = {q["id"]: q for q in json.loads((HERE / json.loads((out / "runs.json").read_text()).get("questions", "questions.json")).read_text())["questions"]}
    files = sorted((out / "answers").glob("*.md"))
    random.Random(7).shuffle(files)
    key, parts = {}, []
    for number, path in enumerate(files, 1):
        key[f"A{number:02}"] = path.stem
    for question in suite.values():
        parts.append(f"# Question: {question['prompt']}\n\nFacts:\n" + "\n".join(f"{i}. {f}" for i, f in enumerate(question["facts"], 1)))
        for answer, stem in key.items():
            if stem.startswith(question["id"] + "--"):
                parts.append(f"## Answer {answer}\n\n" + (out / "answers" / f"{stem}.md").read_text().strip())
    (out / "judge").mkdir(exist_ok=True)
    (out / "judge/packet.md").write_text("\n\n".join(parts) + "\n")
    (out / "judge/key.json").write_text(json.dumps(key, indent=1))


def score(out):
    key, marks = json.loads((out / "judge/key.json").read_text()), json.loads((out / "judge/marks.json").read_text())
    suite = {q["id"]: q for q in json.loads((HERE / json.loads((out / "runs.json").read_text()).get("questions", "questions.json")).read_text())["questions"]}
    totals, missed, bad = {}, {}, []
    for answer, stem in key.items():
        question, arm, repeat = stem.split("--")
        body = squash((out / "answers" / f"{stem}.md").read_text())
        for number in range(1, len(suite[question]["facts"]) + 1):
            quote = squash(marks[answer].get(str(number), ""))
            if quote and quote not in body:
                bad.append(f"{answer} fact {number}")
            hit = bool(quote) and quote in body
            totals.setdefault(arm, {}).setdefault(repeat, 0)
            totals[arm][repeat] += hit
            if not hit:
                missed.setdefault(f"{question} {number}. {suite[question]['facts'][number - 1]}", []).append(arm)
    words = {}
    for run in json.loads((out / "runs.json").read_text())["runs"]:
        words.setdefault(run["run"].split("--")[1], []).append(run["words"])
    for arm, repeats in sorted(totals.items()):
        print(f"{arm}: {[repeats[r] for r in sorted(repeats)]} of 16, median {statistics.median(repeats.values())}, median words {statistics.median(words[arm])}")
    for fact, arms in sorted(missed.items()):
        print("missed", fact, {a: arms.count(a) for a in sorted(set(arms))})
    print("quotes not found in the answer:", bad or "none")


if __name__ == "__main__":
    {"packet": packet, "score": score}[sys.argv[1]](pathlib.Path(sys.argv[2]))
