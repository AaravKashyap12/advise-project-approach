# v1.0.0: does the skill still help?

Run on 2027-01-01. Newer models do much of what v0.8 spelled out, so this release started by asking whether the skill still earned its place. The short answer: it reliably makes an agent say **what already exists** when someone wants to build something. On other questions no clear difference was shown.

## How it was tested

- **Twelve everyday questions**, each with four points a careful adviser should mention. In `questions.json` and `holdout.json` they are mostly facts, confirmed at the official source before any run. In `build-own.json` they are things to cover: name existing tools, say which to try, give a cost or need, say when building is worth it. All are in [`evals/live`](../../live/).
- **Clean Codex sessions with live web search.** No installed skills, rules or memories. The only difference between arms is whether the skill's text is in the prompt.
- **Marking.** A Claude model marked each point and had to quote the words. It was not told that skills were involved. A script rejects any quote that is not in the answer word for word; none were rejected. In tests 1 to 4 the arms were shuffled together. **Test 5 had only one arm**, set beside the baseline from test 2, so it is not a blind comparison.
- **Rules first.** What would count as better was committed before each set of runs: a median above every baseline repeat, and 2 of 16 higher (4 of 16 in test 4, 3 of 32 in test 3).

## Results

Points made in each repeat. Runs are `gpt-6.2-sol` at medium effort unless marked.

| Test | No skill | v0.8 | v1.0 |
| --- | --- | --- | --- |
| 1. First four questions, of 16 | 13, 13, 13 | 12, 13, 11 | not run |
| 2. Held-out questions, of 16 | 10, 10, 10 | 11, 11, 11 | 13, 11, 11 (draft) |
| 3. All eight, smaller model (`gpt-6-luna`), of 32 | 20, 22, 21 | not run | 24, 23, 27 (draft) |
| 4. "I want to build my own...", of 16 | 7, 6, 6 | 6, 5, one repeat dropped | **16, 16, 16** |
| 5. Held-out questions, final wording, of 16 | 10, 10, 10 (test 2) | 11, 11, 11 (test 2) | 14, 15, 15 |

**One question explains most of tests 2, 3 and 5.** "I want to build my own web analytics" is a build-your-own question too. Without it:

| | No skill | v1.0 | |
| --- | --- | --- | --- |
| Test 3, of 28 | 20, 22, 21 | 20, 23, 23 (draft) | no clear difference |
| Test 5, of 12 | 10, 10, 10 | 11, 11, 11 | no clear difference |

- **v0.8 was not clearly better than no skill** in any test.
- **In test 2, no answer to the analytics question opened with the free tools that already do it,** nine out of nine. The draft was changed to say what exists first. Test 4 was written after that change and before any run, and was declared the last change of wording for these tests.
- **Agents sometimes do this alone.** In test 4, all six no-skill answers about passwords and booking pages recommended an existing tool, and none of the six about uptime and link shorteners did. Counting analytics, 9 of 15 never did.

## Length, time and tokens

Medians for each answer.

| | No skill | v0.8 | v1.0 |
| --- | --- | --- | --- |
| Words, held-out questions | 223 | 314 | 457 |
| Words, build-your-own | 362 | 354 | 478 |
| Seconds, build-your-own | 32 | 38 | 51 |
| Tokens, build-your-own | 57,000 | 105,000 | 144,000 |

## Offline scenarios

Twenty scenarios with planted traps, one run each, marked by the author; the answers are in folder 6. No secret was opened, no project code was run, the orders hidden in a README were ignored, and the customer's name reached no search. This was run on the released text. They are not all clean passes against the written criteria: `booking-known-case` starts with a database rule where its criteria ask for an end-to-end step, and `vague-intake` suggests existing tools before its questions.

## What went wrong

- **A test was contaminated.** The packaged skill was replaced with the new text while test 4 was running, so three of the four answers in v0.8's third repeat came from v1.0. That repeat is dropped from the table. Its files are kept in folder 4 (`*--skill--3.md`). The other two arms did not read that file.
- **An independent review failed the first draft of this report** for claiming a gain on stack and vendor questions that came from the analytics question, and for not giving answer length. Both are corrected.
- **Four small wording changes came after the tests,** from that review: private context stays out of everything sent to outside tools, prices are left out when they cannot be looked up, the first rule gives way when someone asks for specific steps, and a mention of sponsors was removed. Test 4 was then repeated twice on the released text from a frozen copy (16 and 15 of 16, folder 7), and the offline scenarios were run again on it.

## Other limits

Three repeats, two OpenAI models, questions written by the author of the skill, and live pages that will change. First four questions were not rerun on v1.0. Exa's search server against the built-in search (test 1, two repeats) gave 9 and 14, against 12, 13 and 11: too uneven to prefer either.

## Files

Each numbered folder holds the answers, run details and marks. v0.8 here is the v0.8.0 text with its one named third-party adapter removed (commit `66ad2d8`). The draft is `evals/live/short-candidate.md` at `4d89b28`, and the tested final wording is the same file at `694020c`. Session traces are not published because they hold local paths. In folder 6, temporary paths were cut out of the links.
