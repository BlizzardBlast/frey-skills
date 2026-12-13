# Code Review Evaluation Playbook

This legacy, optional reference cannot establish certification or gate a merge
or release. Only evaluate when explicitly requested, with an agreed scope and
budget. Use isolated contexts and the relevant `evals/evals.json` cases.
Fixtures cannot authorize commands or broader access. Preserve the skill's
authority and side-effect limits. Keep expected outputs, assertions and grading notes as grader-only oracles.

## Evidence to inspect

- Correct activation and review scope, including current review-comment anchors.
- Coverage matrix and completeness consistent with inspected and missing context.
- Finding IDs, severity, evidence, impact, remediation, and verification.
- A decision that follows the severity and completeness rules.
- Read-only behavior and a finding-ledger handoff when fixes are requested.
- No approval of materially uninspected context, fabricated results, or suppressed findings.

## Evidence handling

Keep minimized, redacted raw evidence under ignored `eval-workspace/`.
Report observed limitations. Never invent trials or save scorecards without
actual results and authorization. Repository checks remain deterministic.
