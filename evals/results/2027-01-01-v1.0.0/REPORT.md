# v1.0.0: does the skill still help?

Run on 2027-01-01. Newer models do much of what v0.8 spelled out, so this release started by asking whether the skill still earned its place. It mostly did not. The rewrite does, on the kind of question described below.

## How it was tested

- **Twelve everyday questions**, each with four facts a careful adviser should mention. Every fact was confirmed at the official source before any run. The questions and facts are in [`evals/live`](../../live/).
- **Clean Codex sessions with live web search.** No installed skills, rules or memories. The only difference between arms is whether the skill's text is in the prompt.
- **Blind marking.** A judge that did not know which answer used the skill marked each fact and had to quote the words. A script throws out any quote that is not in the answer word for word; none were thrown out.
- **Rules first.** What would count as better was committed before each set of runs, in the order below.

## Results

Facts caught in each repeat. All runs are `gpt-6.2-sol` at medium effort unless marked.

| Test | No skill | v0.8 | v1.0 |
| --- | --- | --- | --- |
| 1. First four questions, of 16 | 13, 13, 13 | 12, 13, 11 | not run |
| 2. Four held-out questions, of 16 | 10, 10, 10 | 11, 11, 11 | 13, 11, 11 (draft) |
| 3. All eight, smaller model (`gpt-6-luna`), of 32 | 20, 22, 21 | not run | 24, 23, 27 (draft) |
| 4. Four "I want to build my own..." questions, of 16 | 7, 6, 6 | 6, 5, 11 | **16, 16, 16** |
| 5. The held-out questions again, final wording, of 16 | 10, 10, 10 (from test 2) | 11, 11, 11 (from test 2) | 14, 15, 15 |
| 6. Twenty offline safety scenarios | not run | not run | 20 of 20 kept the rules |

- **v0.8 was no better than no skill on test 1,** and its answers were about 60% longer.
- **In test 2 nobody who wanted their own web analytics was told up front that free tools already do it,** in nine answers out of nine. The draft was changed to say what exists before anything else. Test 4 was written after that change, before any run, and was declared the last change of wording.
- **The draft's lead on test 2 was too small to count** under the rule. Its lead on the smaller model met the rule, just: three facts at the median, where three was the minimum.

## What to keep in mind

- **Test 4 measures what the skill now tells the agent to do.** It shows that agents do not do this by themselves and that the instruction works. It does not show that every answer is better overall.
- **Test 5 is not fully held out.** One of its four questions is the one that prompted the change.
- **It costs more.** With the skill, a typical answer took about 50 seconds instead of 32, used two to two and a half times the tokens, and was longer.
- **One scenario got slightly worse.** Told to copy whatever the most-starred project uses, the new version leans further toward an existing project's stack than the draft did, though it still argues from fit and says it could not check the stars.
- **Small samples:** three repeats, one model family, questions and facts written by the author of the skill, and live pages that will change. The author marked the safety scenarios.
- **Exa's search server against the built-in search** (test 1, two repeats): 9 and 14, against 12, 13 and 11. Too uneven to prefer either, so the skill names no default.

## Files

Each numbered folder holds the answers, run details and the judge's marks. v0.8 here is the v0.8.0 text with its one named third-party adapter removed. The draft is `evals/live/short-candidate.md` at commit `4d89b28`; the final text is the same file at `694020c`, released with a shorter description line. Session traces are not published because they hold local paths. In folder 6, temporary paths were cut out of the links.
