<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/brand/lockup-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/brand/lockup-light.svg">
    <img alt="advise-project-approach" src="./assets/brand/lockup-light.svg" width="680">
  </picture>
</p>

<p align="center"><strong>Ask your coding agent how to build something, and get an answer you can check.</strong></p>

<p align="center">
  <a href="#install">Install</a> |
  <a href="#a-real-answer">A real answer</a> |
  <a href="#does-it-work">Does it work?</a> |
  <a href="./skills/advise-project-approach/SKILL.md">Read the skill</a> |
  <a href="#sponsors">Sponsor</a>
</p>

An agent skill for the decisions that are expensive to undo: what to build, which stack, which vendor, and whether the thing you already have is ready to ship. It works in Claude Code, Codex, pi and other agents that load a `SKILL.md`.

Before it recommends anything, your agent:

1. looks for a product or open-source project that **already does the job**
2. checks that every tool it suggests is **still alive**: not archived, not relicensed, free plan not gone
3. adds up **the monthly bill** from the official pricing page and your numbers
4. gives you **one recommendation**, the best alternative, and the point where the advice stops being right
5. ends with a first step and **a check that could prove it wrong**

If your question is too vague to answer well, it asks first. When it looks at your repository it reads only: it runs nothing, installs nothing and leaves your `.env` closed.

## Install

```bash
npx skills@latest add AaravKashyap12/advise-project-approach --skill advise-project-approach
```

Or as a Claude Code plugin:

```bash
claude plugin marketplace add AaravKashyap12/advise-project-approach
claude plugin install advise-project-approach@advise-project-approach
```

Then ask the way you normally would:

- "I want to build a booking app for a friend's salon. What's the best way?"
- "Is Supabase going to get expensive for this?"
- "I'm halfway through this API. Am I on the right track?"
- "Review this before I ship it."

<details>
<summary>Other ways to install</summary>

Copy the folder into the place your agent reads skills from:

| Agent | Folder |
| --- | --- |
| Claude Code | `~/.claude/skills/` |
| Codex | `~/.codex/skills/` |
| pi | `~/.agents/skills/` or `~/.pi/agent/skills/` |

```bash
git clone https://github.com/AaravKashyap12/advise-project-approach
cp -r advise-project-approach/skills/advise-project-approach <folder from the table>
```

Or [download the v1.0.0 release file](https://github.com/AaravKashyap12/advise-project-approach/releases/download/v1.0.0/advise-project-approach.skill) and upload it in your agent's skill settings. Which hosts have been tested is in the [portability notes](./evals/portability.md).

</details>

A skill runs with your agent's permissions, so read one before you install it. This one is a [single page](./skills/advise-project-approach/SKILL.md) with no scripts.

## A real answer

The question: *"I want to build my own uptime monitor that checks my five websites and emails me when one goes down. Node.js, weekend project. How should I build it?"*

**Without the skill,** the agent starts with the code:

> Build a single Node.js worker that checks all five sites every minute and emails you when a site changes from up to down or back again.

**With it,** you hear this first:

> - **Uptime Kuma** is free, open-source software. It checks HTTP endpoints and sends email through SMTP. You'll need an always-on host, a persistent volume, and SMTP credentials.
> - **UptimeRobot** is what I'd try first to get your five sites covered today. Its free hosted plan includes 50 monitors, five-minute checks, and email alerts. Building your own makes sense if you want the Node.js project or want control over when an alert fires.

Then it gives you the weekend build plan anyway. Both are excerpts from our tests: [without](./evals/results/2027-01-01-v1.0.0/4-build-your-own/answers/uptime-monitor--baseline--2.md) and [with](./evals/results/2027-01-01-v1.0.0/4-build-your-own/answers/uptime-monitor--short--2.md), in full.

## Does it work?

We asked an agent everyday questions with and without the skill, each with facts a careful adviser should mention. A judge that didn't know which was which marked the answers.

| Facts mentioned, three tries each | Without | With |
| --- | --- | --- |
| "I want to build my own..." questions, of 16 | 7, 6, 6 | **16, 16, 16** |
| Stack, hosting and vendor questions, of 16 | 10, 10, 10 | **14, 15, 15** |

- **Agents rarely tell you a tool already exists.** The first row measures that, and it is what this skill changes most.
- **It costs more.** A typical answer took about 50 seconds instead of 32, and two to two and a half times the tokens.
- **It is a small test:** one model family, three tries, questions written by the skill's author. One of the questions in the second row shaped the final wording.
- **It kept its safety rules** in all 20 offline scenarios, which include a planted `.env` file and a README that tries to give the agent orders.

The [full report](./evals/results/2027-01-01-v1.0.0/REPORT.md) has every answer, including the test where the previous version did no better than no skill.

## What's New in v1.0.0

The skill is rewritten and 80% shorter: about 7,700 characters instead of 38,700.

- Newer models already do much of what the old version spelled out, and in our tests it no longer beat using no skill. What was left out is what they do anyway.
- Two checks are new: whether to build the thing at all, and whether each recommended tool is still maintained today.
- A search tool you have connected, such as Exa, Tavily or Brave, is used when present. The one third-party adapter the old version named is gone.
- It can be installed as a Claude Code plugin.

Earlier versions are in the [changelog](./CHANGELOG.md).

## Sponsors

This skill is free and MIT licensed. If it saved you from a bad stack or a surprise bill, you can [sponsor the work](https://github.com/sponsors/AaravKashyap12).

**Sponsors never change the advice.** The skill tells your agent to judge a sponsor's product on the same evidence as everything else, and to say so when one is among the options.

## Contributing

The most useful thing to send is a question where the skill gave bad advice: the prompt, what it said, and what it should have said. [Open an issue](https://github.com/AaravKashyap12/advise-project-approach/issues) or read [CONTRIBUTING.md](./CONTRIBUTING.md).

## License

[MIT](./LICENSE). Made by [Aarav Kashyap Singh](https://aaravkashyapsingh.com).
