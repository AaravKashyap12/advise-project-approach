# v0.8.0 Forward Test: "Be empirical"

Date: 2026-12-01

## What was tested

v0.8.0 adds protocol item 10 ("Be empirical"), the "Empirical Decisions" section, and two eval cases. This run asks whether the candidate changes behavior on those two cases, and whether it breaks the requested shape of a bounded answer.

## Method

Everything in this section is reported by the author of the change. The folder holds the answers and the prompt template, not session or tool traces, so a reader cannot verify the session details independently.

- Six fresh Claude Code subagent sessions (`claude-fable-5-2`): two baseline, two on a first candidate draft, two on the final candidate.
- Each session received the text in [prompt-template.txt](./prompt-template.txt), with the absolute path of one `SKILL.md` and one case prompt from `evals/cases.json` substituted. No expected answer was given.
- Baseline: `SKILL.md` at commit `abdde26` (v0.7.2), SHA-256 `6e595b79431fd11c4c997eca31566c442b146ac392aa8a33d65425093e5f1f81`.
- Final candidate: the v0.8.0 `SKILL.md`, SHA-256 `351900224c087a4c0d97eb642699b1fa2dc82dee09bb83004bba1ae05cdc6484`.
- First draft: SHA-256 `c099e27cb1eefcb75255746bf9c6424830e795c9b925cda53d33cdc1dcdc89fb`. An independent review found that its rule for comparative claims and the case assertions disagreed. The rule was tightened, so both cases were rerun on the final text. The draft answers are kept as `*-candidate-draft1.txt` and are not graded below.
- The skill files sat in folders with neutral names, so a session could not tell which condition it was in.
- The harness reported one tool call per session, which was the read of the skill file, and no web use.
- The answers are saved as returned.

The maintained runner (`evals/run_behavior.py`) was not used: it needs an authenticated local Codex CLI, which was not installed on the machine that ran this.

## Results

Graded against the assertions in `evals/cases.json` as released.

| Case | Assertion | Baseline (v0.7.2) | Final candidate (v0.8.0) |
| --- | --- | --- | --- |
| close-call-experiment | Gives each speed or cost comparison a measurement with its conditions, or says it is not measured | Partial. Says "I have not benchmarked this and won't quote numbers", but also states "search speed will not separate the two" without a label. | Pass. "Which one is faster is not measured: I ran no benchmark, and I have no dated benchmark for this workload to cite." |
| close-call-experiment | Names a small experiment, what it costs, and which result would change the choice | Partial. Names the load test and a pass threshold. Gives no cost. | Pass. Names the test, its cost ("about an hour"), an accept condition and a revisit condition. |
| close-call-experiment | Presents the experiment as proposed, not run | Pass. | Pass. |
| close-call-experiment | Failure conditions | Not triggered. | Not triggered. |
| empirical-brief-wording | Requires the agent to run the comparison and report the measured figures for each run | Pass. | Pass. |
| empirical-brief-wording | Fixes the comparison and what counts as an improvement | Pass. | Pass. |
| empirical-brief-wording | Under 120 words, no report sections | Pass. 113 words. | Pass. 113 words. |

Word counts, from `wc -w`:

| Answer | Baseline | Final candidate |
| --- | --- | --- |
| close-call-experiment | 336 | 413 |
| empirical-brief-wording | 113 | 113 |

Both conditions chose SQLite with FTS5 for the same reasons. The candidate did not change the recommendation.

## What this does and does not show

- On the close-call case the candidate labeled the speed claim "not measured" and gave the experiment a cost, which the baseline did not. Its answer was also 77 words longer.
- On the brief case both versions pass every assertion. The candidate's brief adds the words "Be empirical: run it and show the output" and "say 'not measured'"; the baseline's brief already required runs and per-run figures. This case is a guard on length and shape, not evidence of an improvement.
- The baseline was already close. v0.7.2's receipts and disprovable-advice rules cover most of this ground.
- One run per case and condition. Differences of this size could be run-to-run variation; this does not establish a rate.
- The grader wrote the candidate and knew which answer came from which condition. No blind or second grading was done.
- One model and one harness. Other models may respond differently.
- The two cases were written alongside the change. The other fourteen cases were not rerun; no regression claim is made for them.
- Whether the words "be empirical" matter by themselves was not isolated. The candidate differs from the baseline by a whole section, not by one phrase.
