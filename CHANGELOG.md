# Changelog

## Unreleased

## 1.0.0 - 2027-01-01

- Rewrote the skill at about a fifth of its length (7,900 characters instead of 39,100). With a current model, v0.8 was not clearly better than no skill. Answers with v1.0 are longer still than with v0.8 on most questions: about 480 words against 360 with no skill.
- Added a first rule: when someone wants to build something, name the tools that already do it, which to try first, and what would justify building. Then help them build it. Without the skill, 9 of 15 answers to such requests never recommended an existing tool.
- Added a check that each recommended tool, service or library is still maintained, still licensed the same way and still free where that matters.
- The skill asks fewer questions: it writes down a sensible assumption and answers when one would do.
- Replaced the one named third-party research adapter with any search tool the user has already connected. If the search tool, or its maker, is one of the options, the agent says so and judges it like the rest.
- Added live-research tests with facts confirmed at the source, blind marking, and rules fixed before each run, and a [report](./evals/results/2027-01-01-v1.0.0/REPORT.md) that includes what did not improve.
- Made the repository installable as a Claude Code plugin, with an icon and a marketplace file.
- Added a Sponsor button and a statement in the README that sponsors never change the advice. Updated the author link.
- Moved the offline safety scenarios to a current model.

## 0.8.0 - 2026-12-01

- Added a tenth protocol gate, "Be empirical": sort each claim that carries a recommendation as observed, reported, or reasoned, and give comparative claims a measurement with its conditions or the label "not measured".
- Added an "Empirical Decisions" section: when two options are close, name a small experiment, its cost, and the deciding result, proposed under the existing read-only boundary.
- Added plain proof wording for briefs to other agents, labeled as unmeasured.
- Kept the narrow-advice route compact: labels are folded into a step only where they could change what the user does.
- Added `close-call-experiment` and `empirical-brief-wording` eval cases and a single-run forward test against v0.7.2. One case showed a modest difference and a longer answer; the other showed none. The record states its limits.

## 0.7.2 - 2026-08-31

- Added no-clobber, stale-preview, partial-failure, and recovery guidance for recommendations that change user data.
- Distinguished controlled concurrency checks from sequential retries and implementation defects from architecture failures.
- Clarified explicit project-stage precedence, accepted intake unknowns, safety prerequisites, and user answer limits.
- Added private-query minimization and a no-progress research stopping rule; separated operating-responsibility assumptions from verified prices.
- Hardened package metadata and archive validation, atomic artifact replacement, release consistency, and eval-schema checks with permanent regression tests.
- Added an isolated behavioral runner with synthetic fixture tools, saved source/config fingerprints, and before/after evidence.
- Corrected evaluation claims and labeled illustrative examples separately from measured comparisons.

## 0.7.1 - 2026-08-24

- Tightened narrow-answer proportionality after the v0.7.0 A/B treatment expanded three requested steps into a full report.
- Added an early narrow-advice route that bypasses unnecessary research and full-report contracts for bounded questions.
- Required the first numbered step itself to be an end-to-end vertical slice.
- Required testable escalation thresholds and rejected vague "awkward" or "complexity grows" triggers.
- Extended anti-fashion guidance to unsupported service-layer and folder-structure prescriptions.
- Required every numbered greenfield step to deliver observable product behavior and prevented abstraction extraction before duplication or a failed check is observed.
- Clarified portable support for Codex, Claude Code, pi, Hermes, and other Agent Skills-compatible harnesses.
- Recorded complete A/B outputs and order-reversed grading evidence.

## 0.7.0 - 2026-08-24

- Added implementation-proof planning inspired by the strongest transferable ideas from `lean-engineering`.
- Required the first recommended slice or correction to include observable acceptance behavior and a focused falsification check.
- Added proportionate regression scope and measured escalation signals before recommending heavier architecture.
- Added guidance against speculative structural refactors and unverified claims that proposed checks passed.
- Added a behavioral evaluation case and rubric criterion for implementation-proof quality.

## 0.6.0 - 2026-08-11

- Replaced the oversized README preview with a compact, theme-aware horizontal logo lockup.
- Added additive pi and generic Agent Skills installation guidance without removing Claude or Codex compatibility layers.
- Added `AGENTS.md` as cross-harness repository guidance while retaining `CLAUDE.md` as an import bridge.
- Added a portability evidence matrix that distinguishes structural compatibility from executed smoke tests.
- Added a canonical `VERSION` file and validation that keeps release metadata and the README current-version section aligned.

## 0.5.0 - 2026-08-11

- Added a turn-ending intake gate so vague project ideas cannot receive invented product or stack recommendations before constraints are known.
- Added required evidence status, constraint fit, comparable evidence, alternatives, failure conditions, and next actions to every completed recommendation.
- Added an explicit permission boundary before running repository tests, builds, linters, audits, benchmarks, or dependency installation.
- Added bounded first-pass repository inspection and external-research stopping rules.
- Added a reusable behavioral evaluation matrix, rubric, and the first recorded six-case forward-test report.
- Replaced the growing README test-case list with links to the dedicated `evals/` evidence area.
- Added a theme-aware project mark and compact README navigation.
- Reduced the README release summary to the current version and moved older history to this changelog.

## 0.4.0 - 2026-08-09

- Added a lightweight intake interview for vague pre-build requests while skipping unnecessary questions when constraints are already clear.
- Added user permission before researching current community signals from X, Reddit, and YouTube.
- Added capability routing, source fallback, and evidence-coverage disclosure for external research.
- Added optional Agent-Reach adapter guidance without bundling its dependencies or requiring installation.
- Added external-content prompt-injection and secret-handling guardrails.

## 0.3.0 - 2026-06-01

- Added pricing and operating-cost analysis for managed services, hosting, storage, auth, AI APIs, observability, and vendor lock-in.
- Added explicit "free to start is not cheap to operate" safeguards for stack and vendor recommendations.
- Made tradeoffs more aggressive: what you gain, what you give up, what becomes harder later, and when the recommendation becomes wrong.
- Added vendor-agnostic README guidance for copying `SKILL.md` into non-Claude/non-Codex agent harnesses.
- Added a pricing-focused example showing how generic "use Supabase" advice should be challenged.
- Updated trigger metadata and package metadata for cost/vendor-choice use cases.

## 0.2.0 - 2026-05-30

- Added an explicit decision methodology: constraints, comparables, transferable patterns, tradeoffs, recommendation, and failure conditions.
- Added comparable-project bias safeguards so popularity, stars, and mature-project infrastructure do not override user fit.
- Added repo-size and token-budget guidance for small, medium, large, and huge codebases.
- Added output requirements for inspection scope, skipped areas, transferable patterns, and limits.
- Added A/B comparison examples showing where the skill should change generic AI advice.

## 0.1.0 - 2026-05-29

- Initial public package layout.
- Added `advise-project-approach` skill source under `skills/`.
- Added packaged `.skill` archive under `dist/`.
- Added examples and validation notes for launch/readme proof.
- Added repository maintenance docs: `CONTRIBUTING.md`, `SECURITY.md`, and `CLAUDE.md`.
- Added `.claude-plugin/plugin.json` metadata for plugin-aware installers.
- Added validation and packaging scripts plus a GitHub Actions validation workflow.
- Removed obsolete draft archives for `project-analyzer` and `review-codebase`.
