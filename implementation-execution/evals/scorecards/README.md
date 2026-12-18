# Evaluation scorecards (implementation-execution)

This directory stores recorded external behavioral evaluation scorecards for
`implementation-execution`. Deterministic repository CI validates scorecard schema structure
and internal count/rate consistency only; it does not execute live model trials
or certify universal model behavior.

Rules for every scorecard in this directory:

- Record only actually executed trials with traceable model, harness, commit,
  campaign ID, case list, and limitations.
- Never infer, reconstruct, or fabricate missing trials or scores.
- Retain genuine failures, caveats, and rejected candidates honestly.
- Skill `evals/` directories are excluded from generated Codex plugin bundles
  (`dist/frey-skills`) so installed runtime skills stay compact and clean.

`version: 2` JSON scorecards record multi-arm execution results (`baseline`,
`original`, `skill`, `candidate`), blind-graded scores when applicable, matched
efficiency deltas, and optional full-description routing results (`activation_eval`).
See the repository-level `docs/evaluations.md` summary for methodology and
cross-skill comparisons.
Legacy `version: 1` scorecards remain supported by the repository validator for historical compatibility.
