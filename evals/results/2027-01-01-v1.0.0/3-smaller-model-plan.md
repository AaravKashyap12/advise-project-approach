# Does the short skill help a smaller model?

Written on 2027-01-01, after the first question set was scored and before the held-out set was. The larger model caught most facts without any skill, which leaves little room to help.

- **Runs:** all 8 questions (`questions.json` and `holdout.json`), no skill against the short candidate, three repeats each, on `gpt-6-luna` at medium effort. 48 runs.
- **Scoring:** the same facts, blind judge and quote check as the larger model.
- **Rule:** over all 32 facts, the short candidate is ahead if its median total is above every baseline repeat and at least 3 higher; it is behind if the same holds the other way round. Anything else is no clear difference.
- **Reported either way**, next to the larger model's result. No other model is tried afterwards to find a better number.
