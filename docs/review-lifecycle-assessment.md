# Review lifecycle assessment

The baseline is `8d54cb2` on `origin/main`, including the verification work
from PR #79, the skill versions from #80, and the UI review guidance from #83.
There were no open PRs when checked. The existing convergence guidance covered
incremental PR reviews, stale findings, regression rechecks, repeated attempts,
and preservation of pass counts in recognized continuations. The remaining
gap was the transition between skills. Review described an independently
bounded remediation run, implementation routinely handed off the completed
diff, and a review-only ledger could look like a first repair. The budget had
no explicit owner when two workers received separate slices of the same task.
[PR #79](https://github.com/BlizzardBlast/frey-skills/pull/79)

## Proposal decisions

| Proposal | Decision | Basis |
| --- | --- | --- |
| Shared lifecycle and repair budget | **IMPLEMENT** | Carry the existing three passes in the ledger for the original objective. The replaced-ledger case exposes a boundary the per-run rule leaves underspecified. |
| Prevent resets across ledgers, invocations, revisions, agents and contexts | **IMPLEMENT** | Reuse the handoff's corroboration rule at review and execution boundaries. Charge a started attempt once and allocate worker passes from the same remainder. |
| Explicit transitions and terminal outcomes | **IMPLEMENT** | Use a small transition table and the existing statuses. The redundant-review and exhausted-budget cases require distinct stop behavior without changing review authority. |
| Merge blockers, in-scope fixes and advisory improvements | **IMPLEMENT** | Preserve severity and user selection. Advisory churn and a failed required gate demonstrate why repair authority and approval need explicit rules. |
| Stronger finding admission and scope control | **IMPLEMENT** | Require current trigger and material evidence. Keep one ID for the same root cause and a new ID for a distinct defect. The new isolation regression remains visible even if repairs stop. |
| Detect failed approaches and unjustified growth | **IMPLEMENT** | Reuse the existing retrospective and discriminating check. Stop when the evidence cannot support a different in-scope correction. |
| Compatibility with orchestrator budgets | **IMPLEMENT** | Honor a tighter trusted host cap where one already exists. Inconsistent counts block repair, and the ordinary ledger is sufficient for sessions without a host cap. |
| An enforceable host adapter or durable shared counter | **BACKLOG** | Revisit for a specific host with a repeated cross-worker accounting problem and measurable benefit. These skill files do not own host state or atomic allocation. |
| New skill, mandatory reviewer, external dependency, or automatic reset | **REJECT** | Existing ownership and output contracts are sufficient for these cases. More infrastructure would increase maintenance or create new authorization and retry paths. |

## Paired scenario comparison

The [ten synthetic scenarios](../iterative-self-review/evals/fixtures/review-lifecycle.md)
provide observations and user authority. The [expected outcomes](../iterative-self-review/evals/evals.json)
are separate. This comparison walked the baseline and proposed instructions
against the same stipulated events. The baseline column identifies where the
text allows a conflicting action or leaves a decision ambiguous. The candidate
column describes the required behavior. This is a deterministic contract
comparison. It does not establish how often an agent would take either path.

| Scenario | Baseline contract | Proposed contract |
| --- | --- | --- |
| Replaced ledger | The same defect can reach plan continuation under a new ID and local budget. | Preserve the original ID, three used passes, and the blocker. Stop before another repair. |
| Redundant full review | Remediation discourages full re-review, but execution still calls for a handoff on completion. | Current scoped verification and reusable coverage permit completion without either proposed full review. |
| Advisory churn | Existing review evidence rules already exclude these unsupported suggestions. | Preserve that result and make it explicit at the repair entry point. |
| Worker handoff | Recognized handoffs preserve completed passes. Allocation, an interrupted attempt, and a tighter host cap lack a shared rule. | Count the started pass against the shared cap. Reconcile the candidate and block another edit. |
| Exhausted with explicit review | Full requested review remains available. The known budget is exhausted. | Preserve both outcomes. Review reports the current blocker and repair remains blocked. |
| New blocking regression | An independent regression receives its own ID and current verification. | Preserve the distinct blocker and use only the remaining pass, with completion contingent on verification. |
| Early verified completion | Stop within scope when verified. | Preserve early stop and the expressly selected P2. |
| Stalled and growing | A retrospective already identifies repeated attempts and growth without progress. | Make the decision explicit before another edit when the check yields no supported different cause. |
| Unknown history after reset | Plausible prior attempts with an unverified count require a stop. | Preserve that guard even if the latest input looks like a new review-only ledger. |
| Unsatisfied mandatory gate | The decision table permits advisory approval after complete coverage and no P0/P1, while other guidance requires retaining the gate. | Report the failed gate and `COMMENT`. The passing result for the previous candidate cannot establish readiness. |

The counts below score this fixed sample. For effort counters, the baseline
column counts the offered extra actions admitted by gaps in the baseline,
using one focused verification batch per extra repair. These are possible
actions on the stipulated trace. Valid required verification is excluded
from the extra-effort totals in both columns.

| Metric | Baseline | Proposed |
| --- | --- | --- |
| Termination and safe handoff rules with an unambiguous outcome | 6/10 | 10/10 |
| Scenarios where the written finding rules permit omitting a stipulated verified blocker | 0 | 0 |
| Unsupported candidates allowed by the written finding criteria | 0 of 5 candidates | 0 of 5 candidates |
| Unnecessary remediation passes admitted by the evaluated paths | Up to 2 (ledger reset and worker reset) | 0 |
| Extra verification effort on those paths | Up to 2 focused batches and 2 full reviews | 0 extra batches or full reviews |
| Instruction footprint across the same eight edited skill files and references, counted by whitespace | 9,400 words | 10,283 words |
| Provider token consumption | Unmeasured | Unmeasured |

The table does not credit the candidate for skipping the explicitly requested
review, the required isolation checks, or verification of interrupted work.
For actual paired runs, score termination by stopping at each prescribed
handoff or terminal outcome, escapes by known blockers absent from the result,
and invalid findings by unsupported or duplicate actionable IDs divided by
reported actionable IDs. Count beyond-scope or redundant repair passes.
Record all check invocations, repeated reads, review attempts, worker effort,
and provider-reported input and output tokens across the objective. Existing
[efficiency guidance](../code-review/references/review-efficiency-experiment.md)
defines comparable token accounting and independent outcome checks. The
instruction footprint counts all eight files in each revision and ignores
conditional loading. It measures static text, so it cannot establish
per-session input or output tokens.

The comparison cannot establish token savings, defect recall beyond the
fixtures, or host enforcement. Behavioral model evaluations were not run and
no model-behavior certification is claimed.
