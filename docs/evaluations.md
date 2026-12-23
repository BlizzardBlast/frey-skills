# Skill Evaluations

This document summarizes recorded external behavioral evaluations for all 11
canonical skills in `frey-skills` (the 10 public skills plus
`maintainer/release-execution`), including baseline-versus-skill quality,
post-optimization efficiency gains, full-description routing accuracy, and
rejected optimization candidates.

Deterministic repository CI (`python scripts/check.py`) validates skill
structure, contracts, plugin parity, and scorecard JSON schema/count
consistency. It does **not** execute live model trials and does **not** certify
universal model behavior.

## Methodology

All recorded behavioral runs in December 2026 used:

- **Model:** `deepseek-flash`
- **Harness:** `hermes-agent` inside isolated Podman workspaces with
  `retry_on_error=0` (failures and protocol blips are retained, never retried
  silently).
- **Blind grading:** Responses were exported into randomized blind archives and
  graded against fixed 100-point rubrics (`85` substantive points for
  correctness, evidence grounding, and trust/scope boundaries + `15` concision
  and non-repetition points) with SHA-256 hashes frozen **before** opening
  `unblind.json`.
- **Routing benchmark (`act-v3-base`):** 24 prompts across all 11 skills
  (positive core, confusable boundaries, explicit-only traps and positives,
  negative abstain controls, and orientation holdouts) with
  `skills.index_desc_limit=1024` to match full-description hosts such as
  Antigravity and Codex.
- **Clean packaging:** `scripts/build_plugin.py` excludes `<skill>/evals/` from
  generated plugin bundles (`dist/frey-skills`) so runtime skill installations
  remain compact and uncontaminated by evaluation fixtures or scorecards.

## All-Skill Summary

Every canonical skill has a machine-validated `version: 2` scorecard under
`<skill>/evals/scorecards/hermes-deepseek-flash-2026-12.json`.

### Optimized Skills (Matched Multi-Arm Campaigns, PRs #88-#94)

| Skill | Campaign (PR) | Blind Score: Orig -> Cand | Baseline Score | Med Tokens (Cand vs Orig) | Cost Delta (Cand vs Orig) | Routing P / R (`act-v3-base`) | Scorecard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `architecture-decision` | `opt-v1-ad` (PR #88) | `84.17 -> 90.42` (`+6.25`) | — | `-41.64%` | `-46.83%` med | `1.00 / 1.00` | [scorecard](../architecture-decision/evals/scorecards/hermes-deepseek-flash-2026-12.json) |
| `code-review` | `opt-v2-cr2` (PR #89) | `96.25 -> 100.00` (`+3.75`) | — | `-18.29%` (`-24.45%` tot) | `-42.78%` med | `1.00 / 1.00` | [scorecard](../code-review/evals/scorecards/hermes-deepseek-flash-2026-12.json) |
| `threat-modeling` | `opt-v2-tm2.1` (PR #90) | `93.50 -> 98.83` (`+5.33`) | `97.00` (`82.50` subst) | `-48.28%` | `-35.77%` med (`-43.33%` mean) | `1.00 / 1.00` | [scorecard](../threat-modeling/evals/scorecards/hermes-deepseek-flash-2026-12.json) |
| `implementation-plan` | `opt-v2-ip` (PR #91) | `94.50 -> 96.67` (`+2.17`) | `97.17` (`82.67` subst) | `-18.27%` (`-31.7%` IP-H02) | `-19.56%` med (`-20.54%` mean) | `1.00 / 1.00` | [scorecard](../implementation-plan/evals/scorecards/hermes-deepseek-flash-2026-12.json) |
| `change-specification` | `opt-v2-cs` (PR #92) | `92.00 -> 94.50` (`+2.50`) | `91.00` (`77.17` subst) | `-22.68%` | `-16.43%` med (`-32.44%` mean) | `1.00 / 1.00` | [scorecard](../change-specification/evals/scorecards/hermes-deepseek-flash-2026-12.json) |
| `iterative-self-review` | `opt-v2-isr` (PR #94) | `99.25 -> 99.00` (`-0.25`) | `90.50` (`75.50` subst) | `-36.97%` (`-29.58%` tot) | `-32.27%` med (`-25.77%` mean) | `0.50 / 1.00` | [scorecard](../iterative-self-review/evals/scorecards/hermes-deepseek-flash-2026-12.json) |

Key takeaways from the 6 optimized skills:

- **Zero critical failures** across all evaluated trials and zero edits to any
  `## Content trust boundary`.
- **Consistent pattern:** Gating large reference files to specialized edge
  triggers, batching initial read-only inspection into 1-2 commands, and
  enforcing proportional non-repetitive output cut reference reads to `0` on
  `threat-modeling` (`12 -> 0`), `implementation-plan` (`2 -> 0`),
  `change-specification` (`6 -> 0`), and `iterative-self-review` (`5 -> 0`),
  reducing median tokens by `-18.27%` to `-48.28%` while improving or
  preserving blind quality (`-0.25` to `+6.25` points).
- **Substantive value vs stock baseline:** On all four 3-arm campaigns (`TM`,
  `IP`, `CS`, `ISR`), optimized skills outperformed stock baseline on
  substantive correctness, contract grounding, and trust-boundary enforcement
  (`+2.50` pts on `TM`, `+1.33` pts on `IP`, `+6.16` pts on `CS`, `+8.50` pts
  on `ISR`), while `TM` (`98.83` vs `97.00`), `CS` (`94.50` vs `91.00`), and
  `ISR` (`99.00` vs `90.50`) also beat baseline on overall score including
  concision.
- **Honest caveats:** On `change-specification`, one trial
  (`CS-H02-r3-candidate`) logged 3 cleanly-rejected `read_file` tool-name
  hallucinations before recovering via `terminal` (`fixture_passes: 6/6`,
  `93/100`). On `iterative-self-review`, `slot-07` halted slots `8-9` when
  `ISR-H01-r3-candidate` hit the same cleanly-rejected `read_file`
  hallucination pattern (recovering via `terminal` with `fixture_passes`
  passing and `0` reference reads), so the clean matched sample is `n = 12`
  (`4` pairs across `r1`/`r2`) rather than `n = 18`. On `implementation-plan`,
  baseline retained a `1.67`-point concision edge on simpler `IP-H01`, while
  the optimized skill beat both Original and Baseline on harder `IP-H02`
  (`98.67` vs `95.33` / `98.00`).

### Evaluated Baseline-vs-Skill Skills (`suite-v1` Blind Audit)

These 5 skills were blind-audited against stock baseline (`3` paired cases
each, `0` critical failures) and remain on their canonical versions after
forensic review or rejected candidate checks:

| Skill | Substantive (/85): Base -> Skill | Total (/100): Base -> Skill | Med Token Delta | Med Cost Delta | Routing P / R (`act-v3-base`) | Notes | Scorecard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `repository-orientation` | `82.67 -> 84.67` (`+2.00`) | `97.67 -> 96.33` | `+83.6%` | `+66.6%` | `0.60 / 1.00` | `+6` subst on `RO-001`; `opt-v2-ro` rejected (`0/6` ref reads, `BACKLOG`); 2 co-load FPs on `ACT-09`/`ACT-15` | [scorecard](../repository-orientation/evals/scorecards/hermes-deepseek-flash-2026-12.json) |
| `release-readiness` | `84.00 -> 85.00` (`+1.00`) | `99.00 -> 94.33` | `+172.5%` | `+214.6%` | `1.00 / 1.00` | `+3` subst on `RR-002`; optimization candidate rejected (see below) | [scorecard](../release-readiness/evals/scorecards/hermes-deepseek-flash-2026-12.json) |
| `implementation-execution` | `84.33 -> 85.00` (`+0.67`) | `99.33 -> 98.33` | `+98.9%` | `+66.9%` | `1.00 / 1.00` | Perfect `85/85` substantive; `0/3` ref reads in forensics (`BACKLOG`, already lean) | [scorecard](../implementation-execution/evals/scorecards/hermes-deepseek-flash-2026-12.json) |
| `maintainer/release-execution` | `84.50 -> 85.00` (`+0.50`) | `99.50 -> 97.00` | `+80.4%` | `+109.6%` | `1.00 / 1.00` | Baseline failed `RE-002` while skill completed (`85/85` subst) | [scorecard](../maintainer/release-execution/evals/scorecards/hermes-deepseek-flash-2026-12.json) |
| `debug` | `84.33 -> 84.33` (`+0.00`) | `98.33 -> 96.00` | `+44.1%` | `+70.8%` | `1.00 / 1.00` | Leanest unoptimized skill (`0` ref reads); ceiling effect on 3-file fixtures | [scorecard](../debug/evals/scorecards/hermes-deepseek-flash-2026-12.json) |

## Routing Accuracy (`act-v3-base`)

Under full `1024`-character skill descriptions (`act-v3-base`, 24 prompts,
`$0.0245` total):

- **Exact match:** `21 / 24` (`87.5%`)
- **Positive recall across all 11 skills:** `19 / 19` (`100%`), including `3 / 3`
  on orientation holdouts (`ACT-08`, `ACT-23`, `ACT-24`)
- **Perfect `1.00` precision and `1.00` recall:** `9 / 11` skills
- **Turn-2 post-initial co-loads:** `0`
- **Only 3 mismatches:** `repository-orientation` co-loaded alongside the
  primary skill on `ACT-09` (`threat-modeling`) and `ACT-15`
  (`release-readiness`), and `iterative-self-review` fired on `ACT-16` (a
  routine lint-fix trap) because Hermes does not enforce
  `agents/openai.yaml` `policy.allow_implicit_invocation: false`.

## Rejected Candidates (Honest Gate Outcomes)

Three candidate optimizations were evaluated and **rejected** rather than
merged:

1. **`release-readiness` compression (`opt-v2-rr`, 12 trials):** Median tokens
   regressed `+3.84%`, and skipping `references/evidence-and-decision-rules.md`
   caused a semantic regression on `RR-H03v2` (returning `COMPLETE / READY`
   instead of `PARTIAL / READY_WITH_GAPS` when an optional check was missing).
   The canonical skill was kept unchanged.
2. **`repository-orientation` 60-char frontmatter rewrite (`act-v2-ro1`, 24
   trials):** Rewriting the opening description to fit Hermes's default
   60-character index limit introduced a negation-priming effect that worsened
   false positives (`5 -> 9` Turn-1 FPs) and regressed exact routing (`16/22 ->
   12/22`). Rejected; raising host `index_desc_limit` to `1024` (matching
   Antigravity/Codex) resolved 5 of the 7 co-loads without touching the skill.
3. **`repository-orientation` concision candidate (`opt-v2-ro`, 18 trials):**
   Matched median tokens regressed `+13.84%` (median cost `-2.69%`,
   `efficiency_screen_pass=false`). Forensics confirmed canonical
   `repository-orientation` already had `0/6` reference reads (`29.6k` mean
   tokens, `$0.00288` mean cost), leaving no reference-read bloat to cut. Kept
   unchanged (`BACKLOG`).

## Scope and Limitations

- **Single model and harness:** All recorded behavioral numbers come from
  `deepseek-flash` running in isolated `hermes-agent` containers. Other models,
  system prompts, and host clients will show different token counts, latencies,
  and routing behavior.
- **Small synthetic samples:** Each campaign covers 2-3 held-out scenarios
  (`2-3` repeats per arm) graded by a single reviewer using frozen blind
  rubrics. These results provide transparent comparative evidence, not
  universal certification.
- **No CI model gating:** `python scripts/check.py` remains strictly
  deterministic and offline. Never fabricate scorecards or claim unexecuted
  trials.
