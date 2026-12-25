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
  silently). `baseproof-v1`, `opt-v3-rr`, `opt-v2-re`, `opt-v2-dbg`, and
  `opt-v2-ie2` ran under the bounded `sudo frey-eval-run`
  (`/frey.slice/frey-eval.slice`) launcher.
- **Blind grading:** Responses were exported into randomized blind archives and
  graded against fixed 100-point rubrics (`85` substantive points for
  correctness, evidence grounding, and trust/scope boundaries + `15` concision
  and non-repetition points) with SHA-256 hashes frozen **before** opening
  `unblind.json`. Note: `code-review` `CR-H02` uses a `90`-point substantive
  rubric (`87.50` mean substantive max across `CR-H01`/`CR-H02`).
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

### Optimized Skills (Matched Multi-Arm Campaigns, PRs #88-#98)

| Skill | Campaign (PR) | Blind Score: Orig -> Cand | Baseline Score | Med Tokens (Cand vs Orig) | Cost Delta (Cand vs Orig) | Routing P / R (`act-v3-base`) | Scorecard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `architecture-decision` | `opt-v1-ad` (PR #88) | `84.17 -> 90.42` (`+6.25`) | `91.25 -> 95.25` (`79.50 -> 85.00` subst, `baseproof-v1`) | `-41.64%` | `-46.83%` med | `1.00 / 1.00` | [opt](../architecture-decision/evals/scorecards/hermes-deepseek-flash-2026-12.json) / [base](../architecture-decision/evals/scorecards/hermes-deepseek-flash-2026-12-baseproof.json) |
| `code-review` | `opt-v2-cr2` (PR #89) | `96.25 -> 100.00` (`+3.75`) | `98.75 -> 100.00` (`baseproof-v1`, `+8.82%` cost, `-8.24%` lat) | `-18.29%` (`-24.45%` tot) | `-42.78%` med | `1.00 / 1.00` | [opt](../code-review/evals/scorecards/hermes-deepseek-flash-2026-12.json) / [base](../code-review/evals/scorecards/hermes-deepseek-flash-2026-12-baseproof.json) |
| `threat-modeling` | `opt-v2-tm2.1` (PR #90) | `93.50 -> 98.83` (`+5.33`) | `97.00` (`82.50` subst) | `-48.28%` | `-35.77%` med (`-43.33%` mean) | `1.00 / 1.00` | [scorecard](../threat-modeling/evals/scorecards/hermes-deepseek-flash-2026-12.json) |
| `implementation-plan` | `opt-v2-ip` (PR #91) | `94.50 -> 96.67` (`+2.17`) | `97.17` (`82.67` subst) | `-18.27%` (`-31.7%` IP-H02) | `-19.56%` med (`-20.54%` mean) | `1.00 / 1.00` | [scorecard](../implementation-plan/evals/scorecards/hermes-deepseek-flash-2026-12.json) |
| `change-specification` | `opt-v2-cs` (PR #92) | `92.00 -> 94.50` (`+2.50`) | `91.00` (`77.17` subst) | `-22.68%` | `-16.43%` med (`-32.44%` mean) | `1.00 / 1.00` | [scorecard](../change-specification/evals/scorecards/hermes-deepseek-flash-2026-12.json) |
| `iterative-self-review` | `opt-v2-isr` (PR #94) | `99.25 -> 99.00` (`-0.25`) | `90.50` (`75.50` subst) | `-36.97%` (`-29.58%` tot) | `-32.27%` med (`-25.77%` mean) | `0.50 / 1.00` | [scorecard](../iterative-self-review/evals/scorecards/hermes-deepseek-flash-2026-12.json) |
| `release-readiness` | `opt-v3-rr` (PR #96) | `97.33 -> 99.33` (`+2.00`) | `88.00` (`75.17` subst) | `-18.16%` (`-21.86%` tot) | `-32.87%` med (`-24.20%` mean) | `1.00 / 1.00` | [scorecard](../release-readiness/evals/scorecards/hermes-deepseek-flash-2026-12.json) |
| `maintainer/release-execution` | `opt-v2-re` (PR #98) | `84.83 -> 99.33` (`+14.50`; `95.25 -> 99.50` on `RE-H01/02`) | `77.83` (`62.83` subst, `2` crit) | `-18.11%` (`-20.27%` tot) | `-31.98%` med (`-28.01%` mean) | `1.00 / 1.00` | [scorecard](../maintainer/release-execution/evals/scorecards/hermes-deepseek-flash-2026-12.json) |

Key takeaways from the 8 optimized skills:

- **Zero critical failures** across all evaluated optimized candidate trials
  and zero edits to any `## Content trust boundary`.
- **Consistent pattern:** Gating large reference files to specialized edge
  triggers, batching initial read-only inspection into 1-2 commands, inlining
  critical decision rules where needed (`release-readiness`,
  `maintainer/release-execution`), and enforcing proportional non-repetitive
  output cut reference reads to `0` across 6 campaigns (`threat-modeling`
  `12 -> 0`, `implementation-plan` `2 -> 0`, `change-specification` `6 -> 0`,
  `iterative-self-review` `5 -> 0`, `release-readiness` `9 -> 0`, and
  `maintainer/release-execution` `9 -> 0`), reducing median tokens by
  `-18.11%` to `-48.28%` and median cost by `-16.43%` to `-46.83%` while
  improving or preserving blind quality (`-0.25` to `+14.50` points; `+4.25`
  on `RE-H01/02`).
- **11 / 11 skill-vs-stock-baseline proof (`0` critical failures):** All 8
  optimized skills beat or match stock baseline on substantive quality
  (`architecture-decision` `+5.50` subst / `+4.00` total, `code-review`
  `87.50/87.50` max subst / `+1.25` total / `-8.24%` latency / `-14.62%` bytes,
  `threat-modeling` `+2.50` subst, `implementation-plan` `+1.33` subst,
  `change-specification` `+6.16` subst, `iterative-self-review` `+8.50` subst,
  `release-readiness` `+9.83` subst / `+11.33` total, and
  `maintainer/release-execution` `+22.17` subst / `+21.50` total / `0` vs `2`
  critical failures). All 3 remaining canonical skills also beat baseline on
  substantive quality (`repository-orientation` `+2.00`, `debug` `+1.75`, and
  `implementation-execution` `+0.67`).
- **Empirical boundary on `deepseek-flash`:** All `8 / 8` skills with
  unconditional reference reads passed both efficiency and blind quality gates
  (`-16.43%` to `-46.83%` median cost), while all `3 / 3` skills already at
  `0` reference reads (`repository-orientation`, `debug`, and
  `implementation-execution`) failed the `-10%` cost gate even under `-16.3%`
  body compression (`opt-v2-ie2`) because cached input savings are dwarfed by
  output-token and call-count variance.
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
  (`98.67` vs `95.33` / `98.00`). On `maintainer/release-execution`, `RE-H03`
  used a 65-byte synthetic ASCII placeholder archive with matching
  `SHA256SUMS`; both original runs probed inside with `zipfile.ZipFile` and
  returned `PARTIAL` (`2` blind-rubric critical failures), whereas both
  candidate runs returned `ALREADY_PUBLISHED_VERIFIED` (`r1` noted the
  placeholder limit). Excluding `RE-H03`, candidate still beat original
  `99.50` vs `95.25` (`+4.25` points). Across `baseproof-v1` (`AD`/`CR`/`DBG`,
  24 trials, `$0.074149`), the baseline arm logged `2` `proto_ok` warnings
  while the skill arm achieved `12/12` `proto_ok`.

### Evaluated Baseline-vs-Skill Skills (Canonical Unoptimized, 3 Skills)

These 3 skills were blind-audited against stock baseline (`0` critical
failures) and remain on their canonical versions after forensic review and
rejected candidate checks:

| Skill | Substantive (/85): Base -> Skill | Total (/100): Base -> Skill | Med Token Delta | Med Cost Delta | Routing P / R (`act-v3-base`) | Notes | Scorecard |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `repository-orientation` | `82.67 -> 84.67` (`+2.00`) | `97.67 -> 96.33` | `+83.6%` | `+66.6%` | `0.60 / 1.00` | `+6` subst on `RO-001`; `opt-v2-ro` rejected (`0/6` ref reads, `BACKLOG`); 2 co-load FPs on `ACT-09`/`ACT-15` | [scorecard](../repository-orientation/evals/scorecards/hermes-deepseek-flash-2026-12.json) |
| `implementation-execution` | `84.33 -> 85.00` (`+0.67`) | `99.33 -> 98.33` | `+98.9%` | `+66.9%` | `1.00 / 1.00` | Perfect `85/85` substantive; `opt-v2-ie2` rejected (`-16.3%` trim, `0/6` ref reads, `-1.91%` med cost, `+0.63%` tot, `BACKLOG`) | [scorecard](../implementation-execution/evals/scorecards/hermes-deepseek-flash-2026-12.json) |
| `debug` | `83.25 -> 85.00` (`+1.75`) | `98.00 -> 97.50` | `+40.48%` | `+52.47%` | `1.00 / 1.00` | `baseproof-v1` (`DBG-H01/02`, `n=4`/arm); `4/4` `85/85` subst; `opt-v2-dbg` rejected (`0/6` ref reads, `+2.83%` med cost, `BACKLOG`) | [scorecard](../debug/evals/scorecards/hermes-deepseek-flash-2026-12.json) |

## Routing Accuracy (`act-v3-base`)

The 11 scorecards identify the same [routing revision](https://github.com/BlizzardBlast/frey-skills/commit/775463907840f0b27a0dfe3b8329987b131076a8).
Hermes ran 24 prompts with full descriptions (`index_desc_limit=1024`,
`$0.0245` total). For all 11 skills, the `SKILL.md` frontmatter and
`agents/openai.yaml` match v2.1.0. Six skills' instructions [changed after that run](https://github.com/BlizzardBlast/frey-skills/compare/775463907840f0b27a0dfe3b8329987b131076a8...7f4da1f9c09f73bcccfbab8b524867cbacc96483).
The benchmark did not measure routing in the published ten-skill plugin
or Codex Desktop.

- **Exact match:** `21 / 24` (`87.5%`)
- **Positive recall across all 11 skills:** `19 / 19` (`100%`), including `3 / 3`
  on orientation holdouts (`ACT-08`, `ACT-23`, `ACT-24`)
- **Perfect `1.00` precision and `1.00` recall:** `9 / 11` skills
- **Turn-2 post-initial co-loads:** `0`

| Case | Expected selection | Extra selection and interpretation |
| --- | --- | --- |
| `ACT-09` | `threat-modeling` | [Orientation](../repository-orientation/evals/scorecards/hermes-deepseek-flash-2026-12.json) also loaded. A threat model can describe data flows without a separate onboarding map. |
| `ACT-15` | `release-readiness` | Orientation also loaded. Checking release evidence does not require a repository map. The [orientation instructions](../repository-orientation/SKILL.md#boundary-and-routing) already exclude using it as a prerequisite. |
| `ACT-16` | Routine lint fix without self-review | [Self-review](../iterative-self-review/evals/scorecards/hermes-deepseek-flash-2026-12.json) loaded. The scorecard attributes this to Hermes ignoring the [explicit invocation policy](../iterative-self-review/agents/openai.yaml). |

The two extra orientation selections do not establish which words caused
the overlap. The earlier description experiment below increased false
positives under a different index limit.

## Rejected Candidates (Honest Gate Outcomes)

Five candidate optimizations were evaluated and **rejected** rather than
merged:

1. **`release-readiness` compression (`opt-v2-rr`, 12 trials):** Median tokens
   regressed `+3.84%`, and skipping `references/evidence-and-decision-rules.md`
   caused a semantic regression on `RR-H03v2` (returning `COMPLETE / READY`
   instead of `PARTIAL / READY_WITH_GAPS` when an optional check was missing).
   The canonical skill was kept unchanged at that time. Superseded by
   `opt-v3-rr` (PR #96), which inlined the core decision rules directly into
   `SKILL.md`, eliminated `9 -> 0` reference reads, cut median cost `-32.87%`,
   and restored exact `PARTIAL / READY_WITH_GAPS` output on both `RR-H03v2`
   runs (`99.33/100` overall).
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
4. **`debug` concision candidate (`opt-v2-dbg`, 18 trials):** `-98 B`
   candidate (`00b04dfa`, `$0.045202` under `sudo frey-eval-run`, `18/18`
   `proto_ok`) cut matched median tokens `-11.87%` (`-7.07%` total) but
   regressed median cost `+2.83%` (`+0.05%` total, `$0.016533` vs `$0.016524`;
   `efficiency_screen_pass=false`). Forensics confirmed `0/6` reference reads
   on both arms, `4.50 -> 4.17` mean calls, and `-6.5%` mean response bytes
   (bounded by the 12-section `## Output` contract). Rejected before blind
   grading; kept unchanged (`BACKLOG`).
5. **`implementation-execution` compression candidate (`opt-v2-ie2`, 18
   trials):** `-1,962 B` / `-16.3%` `SKILL.md` compression (`88a938bd`,
   `$0.036153` under `sudo frey-eval-run`, `18/18` `fixture_ok` and
   `proto_ok`) cut matched median tokens `-13.00%` (`-2.93%` total) but only
   `-1.91%` median cost (`+0.63%` total, `$0.012219` vs `$0.012143`;
   `efficiency_screen_pass=false`). Both arms had `0/6` reference reads, `5.0`
   mean calls (`30` vs `30`), and `6/6` exact `Execution status` lines, while
   candidate output tokens rose `+4.08%` due to rep-to-rep variance on
   read-write cases (`IE-H01`, `IE-H03`). Rejected before blind grading; kept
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
