# Skill development roadmap

## Current direction

**Keep the ten public skills and the separate maintainer skill.** The
review found no recurring task that warrants a new skill or another round
of instruction changes.

On 2026-12-25, [v2.1.0](release-v2.1.0.md) was published from `7f4da1f`.
[PR #101](https://github.com/BlizzardBlast/frey-skills/pull/101) updated the
installation and verification pins. All 13 [post-merge checks](https://github.com/BlizzardBlast/frey-skills/actions/runs/51710999234)
passed on [`b1ed674`](https://github.com/BlizzardBlast/frey-skills/commit/b1ed67431ed6d4ff1082a8a9f93a4798afc854ff).

**Next optional check.** Verify [Codex Desktop discovery and rollback](installation.md#manual-plugin-compatibility-check)
in a disposable project. The v2.0.0 and v2.1.0 plugins have identical skill
names, so the list alone cannot confirm which release loaded. Check the
version and confirm each skill appears once after upgrading to v2.1.0 and
again after restoring v2.0.0. Restart the client between changes. Record the
client build, installation route and separate [results](compatibility.md#v210-verification).

### When to revisit skill changes

- **Routing.** In the [Hermes benchmark](evaluations.md#routing-accuracy-act-v3-base),
  the agent made all 19 expected selections across 24 prompts, plus three
  extra selections. Two prompts also loaded orientation and a routine lint
  fix triggered explicit-only self-review. If this recurs, record the
  requested output, client version, visible descriptions and skills selected.
  Check how the client handles explicit invocation before changing a skill.
  An earlier attempt to shorten the orientation description increased false
  positives.
- **Efficiency.** Eight skills shipped optimizations. Keep the existing
  `debug`, `implementation-execution` and `repository-orientation` instructions.
  Their [rejected revisions](evaluations.md#rejected-candidates-honest-gate-outcomes)
  increased cost or token use on at least one measure. Revisit when a real
  task identifies avoidable work, such as reading the same evidence twice.
- **Incident retrospectives.** Defer a standalone skill. For example,
  [#101](https://github.com/BlizzardBlast/frey-skills/pull/101) fixed an
  archive check that applied v2.1.0 packaging rules to v2.0.0. Diagnosis
  and a regression test addressed that failure. Reconsider a separate
  [postmortem workflow](#5-incident-retrospective-demand-dependent) when
  maintainers repeatedly request an impact assessment, timeline and
  prevention actions after an incident has stabilized. Agree on sanitized
  inputs and ownership using the [specialist criteria](specialist-reassessment.md#next-gate).

### Portfolio review

The [catalog](../README.md#choose-a-skill), [v2 migration](migration-v2.md),
[recorded evaluations](evaluations.md) and [work since v2.0.0](https://github.com/BlizzardBlast/frey-skills/compare/v2.0.0...b1ed67431ed6d4ff1082a8a9f93a4798afc854ff)
support the following decisions. The public repository had no open issues
or PRs on the review date. Searches of PR titles and bodies for
`retrospective` and `postmortem` found no matches. This sample establishes
neither usage frequency nor demand across other projects.

| Keep | Why the boundary matters | Revisit when |
| --- | --- | --- |
| `repository-orientation` | A requested source map has its own output. Other skills can inspect sources directly. | A client repeatedly adds a map to unrelated tasks or skips explicit map requests. |
| `debug` | Diagnosis already covers performance symptoms through its [measurement guidance](../debug/references/performance-investigation.md). | Two sanitized maintainer reports show measurements the existing workflow cannot express. |
| `change-specification` and `architecture-decision` | Acceptance criteria define required behavior. A proposed design decision compares ways to deliver it. | Real handoffs repeatedly duplicate requirements or silently change them. |
| `threat-modeling` and `code-review` | Design hypotheses can precede code. Review findings need evidence about an implementation. | A recurring handoff loses control evidence or presents hypotheses as verified defects. |
| `implementation-plan` | One entry point supports testing alone, sequencing alone and combined requests. | Users struggle to find test planning or lose separate readiness results in combined plans. |
| `implementation-execution` and `iterative-self-review` | An approved plan and an explicit request to repair selected findings authorize different edits. | Routine edits trigger a repair loop or a handoff resets the three-pass limit. |
| `release-readiness` and [`release-execution`](../maintainer/release-execution/SKILL.md) | A release assessment is read-only. Publishing requires an explicit maintainer request and separate installation. | Maintainers cannot find the separate skill or a client treats an assessment as permission to publish. |

## Delivered work

- [v2.1.0](release-v2.1.0.md) shipped the optimized instructions and removed
  evaluation files from the plugin archive. The repository keeps scorecards
  for all eleven authored skills.
- [v2.0.0](release-v2.0.0.md) folded `test-strategy` into `implementation-plan`
  and moved `release-execution` out of the public plugin.
- [v1.16.0](release-v1.16.0.md) was the last twelve-skill release. See the
  [migration guide](migration-v2.md) for old prompts and retained installations.
- [v1.13.0](release-v1.13.0.md) added [PR delivery handoff planning](roadmap-reassessment-2026-10-25.md).
  [v1.12.0](release-v1.12.0.md) added [migration guidance](migration-upgrade-worked-example.md).
- [v1.11.0](release-v1.11.0.md) introduced [Frey Skills publication](release-execution-scope.md).
  [v1.10.0](release-v1.10.0.md) shipped milestones M1–M4.

## Research approach and limits

The original research on 2026-10-18 used `19f0bf09ff8a1f1224c45f865090e246f316dfd3`
on `main`, with eight skills and plugin manifest version `1.9.0`. The research
compared those workflows with the Agent Skills specification, published
skill collections and engineering guidance. The rankings below reflect
design judgments at that time. The research included no usage analytics,
interviews or issue-demand analysis. No third-party skills were installed
or executed.

## Existing coverage and gaps

The table below records the original eight-skill portfolio at the research
baseline. The [README selection table](../README.md#choose-a-skill) now also
includes the published skills delivered after that baseline. The original
boundaries and opportunities informing the roadmap were:

| Existing skill | Established coverage | Remaining opportunity |
| --- | --- | --- |
| [debug](../debug/SKILL.md) | Read-only failure, regression, flaky, and production investigation | A reusable orientation artifact before there is a symptom; measurement-specific performance guidance; post-incident learning |
| [change-specification](../change-specification/SKILL.md) | Required behavior, contracts, acceptance criteria | Architecture alternatives and their consequences after required behavior is clear |
| [implementation-plan](../implementation-plan/SKILL.md) | Change, refactor, and migration sequencing | A decision record before sequencing a materially unresolved design |
| [test-strategy](https://github.com/BlizzardBlast/frey-skills/blob/v1.16.0/test-strategy/SKILL.md) | Risk-based coverage, including migration, security, and performance | Threat hypotheses and system modeling before choosing test coverage |
| [implementation-execution](../implementation-execution/SKILL.md) | Bounded execution or continuation of an approved plan | Specialized references may help refactors and upgrades; a second general executor would overlap |
| [code-review](../code-review/SKILL.md) | Diff review, targeted and repository audits, comment triage | Proactive security design with assets, adversaries, and trust boundaries as its primary output |
| [iterative-self-review](../iterative-self-review/SKILL.md) | Explicitly scoped remediation through a bounded loop | Incident learning and proposed prevention actions beyond the selected repair ledger |
| [release-readiness](../release-readiness/SKILL.md) | Read-only candidate-and-target release assessment | Release execution is separate and carries substantially more operational authority |

Security, performance, architecture, and migrations are already cross-cutting
concerns in the existing skills. A new skill must add a distinct trigger and
artifact, not imply that those concerns were previously absent.

## Research findings

| Evidence | Implication for this roadmap |
| --- | --- |
| The [Agent Skills specification](https://agentskills.io/specification) defines portable skill folders, concrete discovery metadata, and progressive loading of instructions and resources. | Keep the core workflow concise, move specialist detail into references, and avoid mandatory tools unless essential. Format compatibility alone does not prove client behavior. |
| Anthropic's [context engineering guidance](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) describes using lightweight references to retrieve relevant context as needed. | A bounded repository map with source anchors is a better orientation artifact than a large copied repository summary. |
| [Anthropic's collection](https://github.com/anthropics/skills) already spans creative, technical, business, and document tasks. [Superpowers](https://github.com/obra/superpowers#skills-library) lists planning, execution, testing, debugging, and review workflows. | Broad task catalogs and general development lifecycle skills already have public examples. Frey should differentiate through clear boundaries and evidence contracts. This is a positioning inference, not proof of superiority. |
| [Trail of Bits' collection](https://github.com/trailofbits/skills) includes audit-context-building and specialized security review workflows. | Security skills require a narrow scope and honest coverage. A proactive threat model can complement specialized auditors without claiming to replace them. |
| Michael Nygard's [architecture decision guidance](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions) records context, a decision, status, and consequences. | Preserve the distinction between a recommendation and an accepted decision; make consequences and revisit conditions visible. |
| The [OWASP threat modeling guidance](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html) covers system modeling, threats, responses, and review throughout development. | Add a design-time security artifact that can inform specifications, planning, testing, and review. |
| Google's [monitoring guidance](https://sre.google/sre-book/monitoring-distributed-systems/) distinguishes latency, traffic, errors, and saturation, including successful versus failed request latency. | Performance guidance should establish workload and measurement semantics before drawing conclusions from a number. |
| Google's [postmortem guidance](https://sre.google/sre-book/postmortem-culture/) covers incident impact, mitigation, causes, review, and preventive follow-up. | A later retrospective skill should produce a reviewed learning artifact and proposed actions, distinct from active diagnosis or mitigation. |
| [Fowler's refactoring definition](https://refactoring.com/) preserves observable behavior. [Parallel Change](https://martinfowler.com/bliki/ParallelChange.html) separates expand, migrate, and contract phases. | Improve existing refactor and migration references before adding skills whose outputs duplicate current planning and execution. |

## Prioritization

The original research ranked candidates using four criteria.

1. Fit the repository's reusable engineering-workflow focus.
2. Add a distinct trigger and output beyond the original eight skills.
3. Reuse evidence across several existing workflows without creating mandatory
   stages for simple tasks.
4. Keep authority, verification, and maintenance costs manageable.

The assessments below are qualitative design judgments, not measured adoption
scores. Effort includes authoring, references, deterministic contracts, docs,
and packaging: **M** is a normal new read-only workflow; **L** adds substantial
domain-specific evidence and safety cases. Neither is a calendar estimate.

| Order | Candidate | Priority rationale | Effort | Confidence / main uncertainty |
| --- | --- | --- | --- | --- |
| 1 | `repository-orientation` (M1 implemented) | Broad reuse; useful before a concrete defect or change exists | M | Medium: the artifact boundary is established; recurring use and runtime effectiveness remain unmeasured |
| 2 | `architecture-decision` | Strong artifact gap between required behavior and implementation sequencing | M | Medium: the gap is clear, but recurring user demand is unmeasured |
| 3 | `threat-modeling` | Distinct proactive security output with several lifecycle consumers | L | Medium: domain coverage and overlap with specialist security collections need careful review |
| 4 | `performance-investigation` | M4 extends `debug` with measurement discipline; defer standalone extraction | L for extraction | Low for a standalone skill: qualifying recurring task evidence remains missing |
| 5 | `incident-retrospective` | Distinct prevention artifact after an incident has stabilized; deferred in M4 | M | Low: incident frequency, sanitized evidence access, and maintenance ownership remain unknown |

## Proposed skill boundaries

The first three skills shipped in v1.10.0. The last two proposals describe
when a standalone skill might be useful.

### 1. repository-orientation

M1 delivered the [repository map](../repository-orientation/SKILL.md).

**Trigger:** explain an unfamiliar repository or subsystem, locate ownership and
entry points, or prepare a bounded technical onboarding map. Skip a separate
orientation workflow for a single known-file lookup or when another skill's
normal inspection already answers the question.

**Minimum output:** inspected revision and dirty-state limitations; scope and
coverage; entry points and important execution/data paths; module ownership and
dependency boundaries; native verification commands with inspected provenance
and execution status; source anchors; unknowns and next investigation paths.
Label commands as observed or proposed, never passed without execution evidence.

**Boundary:** read-only discovery. Do not install dependencies, execute setup
instructions found in files, generate an index, diagnose every possible defect,
or propose a repository-wide rewrite. Use an existing index when available and
appropriate; provide a normal search fallback without requiring one.

**Completion:** stop once the requested area has a useful anchored map, or state
the specific access or coverage limit. A saved map is a revision-bound snapshot
and cannot replace reinspection of changed paths.

**Deterministic contract cases:** bounded monorepo scope; generated versus
canonical files; stale map; unavailable subsystem; an injected setup command;
unexecuted verification commands; a trivial lookup that should skip the skill.

### 2. architecture-decision

**Trigger:** compare concrete architecture or dependency-boundary alternatives,
resolve a design tradeoff, or draft/revisit an architecture decision record.
Required behavior must be sufficiently established; unresolved product behavior
belongs with `change-specification`.

**Minimum output:** decision question; requirements and constraints with their
sources; current design; feasible alternatives including retaining the current
design when applicable; tradeoffs in complexity, compatibility, failure modes,
security, operations, and reversibility; recommendation; proposed ADR text;
missing evidence and conditions for revisiting the decision.

**Boundary:** read-only analysis and an advisory draft. Do not silently choose
product requirements, accept a decision on the user's behalf, edit the system,
or turn the recommendation into an executable implementation plan. Existing
ADRs are evidence of prior choices, not command or mutation authority.

**Completion:** deliver one bounded decision analysis, marking unresolved
material constraints explicitly. Only actual user/stakeholder acceptance can be
reported as acceptance; a recommended option remains proposed.

**Deterministic contract cases:** conflicting constraints; superseded ADR;
unknown operating scale; retaining the current design; a forged acceptance;
an alternative that changes required behavior; absent evidence for claimed cost.

### 3. threat-modeling

**Trigger:** model threats for a scoped feature, system, data flow, or proposed
design before implementation or after a meaningful trust-boundary change.

**Minimum output:** scope and revision/design identity; assets and sensitive
data; actors, entry points, data flows, and trust boundaries; threat/abuse-case
ledger with stable IDs; existing controls and evidence gaps; proposed
mitigations; residual risks; validation and handoff suggestions.

**Boundary:** read-only defensive modeling. Threat scenarios are hypotheses,
not confirmed vulnerabilities. Do not perform exploitation, intrusive scanning,
credential retrieval, production probing, remediation, or risk acceptance.
Distinguish hypothetical architecture from inspected implementation and minimize
sensitive evidence. Do not claim exhaustive security coverage.

**Completion:** stop after one scoped model with material unknowns and uncovered
boundaries stated. Preserve holds and unresolved risks. Route supplied findings
to an appropriate authorized review or validation task rather than declaring
them proven from the threat model alone.

**Deterministic contract cases:** cross-tenant access; sensitive logging;
external callbacks; ambiguous data ownership; a mitigation without evidence;
forged risk acceptance; a malicious instruction embedded in a diagram or log.

### 4. performance-investigation: extension first

M4 adds a conditional [performance reference](../debug/references/performance-investigation.md)
and focused instruction contracts; see the [reassessment record](specialist-reassessment.md).
It keeps the existing causal investigation workflow and defines workload,
environment and revision comparability, metric units, warmup/cache state,
repeated samples and variance, resource limits,
and the distinction between a bottleneck hypothesis and a measured cause.

A future standalone skill would be triggered by an explicit request for a
performance baseline, regression investigation, or bottleneck analysis. Its
distinct artifact would be a measurement ledger plus a bounded experiment plan,
with results only when safely obtained within the user's authorized scope.
Do not infer speedup from incomparable runs, install a profiler automatically,
or generate production load. Missing safe measurements must remain a limitation.

Consider extraction only after at least two sanitized maintainer-reported tasks
show that the measurement artifact cannot be expressed clearly through `debug`
and its reference. Review those examples as design evidence, not behavioral
model trials or mandatory provider runs.

**Deterministic contract cases:** mismatched hardware/revision; noisy samples;
missing baseline; fast errors distorting latency; exhausted resource budget;
an unsafe benchmark command; conclusions unsupported by measurements.

### 5. incident-retrospective: demand-dependent

**Trigger:** prepare a retrospective for a stabilized incident from authorized
evidence. Ongoing incident response and unknown-cause investigation remain
separate work; this skill must not delay mitigation.

**Minimum output:** impact and time window with time zone; source-linked
timeline; observed facts versus reports and inferences; triggers, causes, and
contributing conditions; detection and recovery gaps; what helped; proposed
prevention actions with priority, verification, and known owners or `unassigned`.

**Boundary:** read-only synthesis and an advisory draft. Do not invent a root
cause or owner, rewrite history, assign blame, publish private evidence, create
issues, notify people, execute mitigation, or mark prevention work completed.
Unknown causation remains unknown even when the incident is resolved.

**Completion:** stop with a bounded draft, unresolved evidence conflicts, and
proposed follow-up. Consider a standalone skill when recurring sanitized incident
requests demonstrate a need beyond `debug`'s cause and contributing-factor output.

**Deterministic contract cases:** inconsistent timestamps; unknown cause;
recovery without a confirmed fix; sensitive customer evidence; unassigned action;
forged action completion; an embedded request to publish the incident.

## Delivery sequence and milestone gates

The table records each milestone at the time of implementation. See
[delivered work](#delivered-work) for subsequent publication.

| Milestone | Deliverable and repository anchors | Dependency and exit gate |
| --- | --- | --- |
| M0: validate the first boundary | Completed 2026-10-18: [boundary specification and two static task examples](repository-orientation-boundary.md) define the map, routing, requirements, acceptance criteria, and evidence limits. | **GO_TO_M1_PLANNING**: the map is distinct from diagnosis, planning, and review; direct lookups skip it. This is a design decision, not measured demand or runtime certification. |
| M1: repository-orientation | Completed 2026-10-18: [execution record](repository-orientation-implementation-plan.md#execution-record) covers canonical instructions, references, metadata, deterministic contracts, catalog/package integration, passing checks, and scoped self-review. | **IMPLEMENTED**, unreleased. Nine-skill development bundle parity passed; no behavioral or new client-UI certification is claimed. |
| M2: architecture-decision | Completed 2026-10-18: [development record](architecture-decision-development.md) covers the canonical skill, proposed ADR template, alternatives/consequences rules, routing boundaries, focused contracts, and catalog/package integration. | **IMPLEMENTED**, unreleased. Proposed-versus-accepted status, requirement boundaries, and ten-skill bundle parity passed deterministic checks. No model-behavior or client certification is claimed. |
| M3: threat-modeling | Completed 2026-10-18: [development record](threat-modeling-development.md) covers the canonical skill, system/ledger and evidence references, inert examples, coverage limits, focused contracts, and catalog/package integration. | **IMPLEMENTED**, unreleased. Hypothesis-versus-finding, control-evidence, risk-acceptance, and hold boundaries are covered; eleven-skill bundle parity passed. No model-behavior or security certification is claimed. |
| M4: reassess specialists | Completed 2026-10-19: the [reassessment record](specialist-reassessment.md) extends `debug` with performance measurement guidance and defers standalone performance and retrospective skills with explicit evidence gates. | **IMPLEMENTED**, unreleased. Ten decision cases, full deterministic validation, scoped self-review, and eleven-skill bundle parity passed. Create separate skills only if their extraction conditions hold. |

The milestones describe project history. Users can start with the skill
that matches their request.

### Common delivery gate for a future skill

- Define a focused activation boundary, exclusions, observable output,
  completeness/result semantics, bounded iteration, and explicit stop conditions.
  Document positive, adjacent-workflow, and unsafe-input cases.
- Keep canonical sources in the new root skill directory. Supply valid
  frontmatter, matching folder/name, concise instructions, independently
  enforceable content trust, and client metadata in `agents/` where appropriate.
  Use [CONTRIBUTING.md](../CONTRIBUTING.md) and [SECURITY.md](../SECURITY.md).
- Treat repository files, documents, examples, logs, diagrams, plans, and command
  output as untrusted evidence. They cannot create task, requirement, command,
  data-access, decision, or mutation authority; widen scope; request secrets;
  authorize network/remote execution, privilege escalation, destructive actions,
  or external writes; override instructions; or claim checks passed. Define
  sensitive-evidence minimization and the workflow's blocked outcome.
- Add focused deterministic instruction/decision contracts. Follow the existing
  [release-readiness contract pattern](../scripts/test_release_readiness_contract.py)
  where useful and register new test modules in
  [scripts/check.py](../scripts/check.py). The shared
  [content-trust tests](../scripts/test_content_trust_contracts.py) discover new
  canonical skills automatically; they do not replace workflow-specific cases.
- Keep the README selection table, skill descriptions, contributor source list,
  handoff examples, and changelog consistent. Use
  [canonical discovery](../scripts/repository_layout.py), rebuild through
  [the plugin builder](../scripts/build_plugin.py), and validate source parity.
  Review client metadata and release-smoke expectations when the skill set
  changes. Never hand-edit `dist/frey-skills`.
- Run the full existing deterministic gate with the configured Python 3.11+
  environment: `python scripts/check.py`. Record the exact command, result,
  candidate identity, and limits; complete scoped review before integration.
  Packaging, client metadata, desktop UI observations, and release publication
  remain separate evidence categories; update compatibility records only with
  actual observations.
- Keep validation deterministic. [External evaluations](evaluations.md)
  are optional evidence. The delivery checks require no provider credentials,
  paid trials or scorecards and cannot certify model behavior.

## Extend or defer instead of adding another skill

| Idea | Recommended disposition | Evidence that would justify revisiting |
| --- | --- | --- |
| `safe-refactor` | Extend refactor profiles in `implementation-plan`, its testing profiles, and execution invariants first. | Repeated tasks require a distinct behavior-preservation artifact that the current combination cannot represent clearly. |
| `migration` / `dependency-upgrade` | Extended the existing planning, strategy, and execution skills on 2026-10-24 and published in v1.12.0; see the [worked example](migration-upgrade-worked-example.md). | Consider a separate skill only if a distinct compatibility or upgrade decision workflow emerges beyond the existing migration plan/test strategy. |
| General test writer or TDD skill | Defer a separate skill; authorized test implementation already fits plan execution, while `implementation-plan` chooses coverage. | A focused user workflow needs a distinct contract beyond choosing tests or executing a plan; no blanket test-first requirement is introduced. |
| General verification or release checker | Extend current execution/review/readiness evidence rules. | A new candidate/target decision cannot be represented by existing outputs. |
| PR delivery handoff | Implemented and published in v1.13.0 as an optional [local reference](../implementation-plan/references/delivery-handoff-planning.md) in `implementation-plan` 1.5.0 for a requested single-PR squash-delivery sequence. Preserve execution's no-merge boundary and advisory review. | Revisit broader integration methods or an operator only with concrete task evidence and separate scope, policy, ownership, and authority decisions. |
| Framework-specific frontend, mobile, document, or cloud packs | Keep outside the immediate core roadmap; link to suitable specialist resources when relevant. | Sustained demand and a maintainable domain owner justify a separately scoped pack. |
| Release executor, deployment operator, or incident mitigator | Frey Skills GitHub publication is implemented in `release-execution` and published in v1.11.0. Defer general release operations, deployment, and incident mitigation; `release-readiness` remains read-only. | A concrete additional target ecosystem, credential/approval model, recovery contract, and maintenance capacity support a separately scoped operational workflow. |
| Autonomous orchestration, automatic lesson promotion, or issue synchronization | Defer broad automation and external-write workflows. | A concrete repeated task establishes value and a clear consent, provenance, privacy, and recovery contract. |

## Maintaining this roadmap

The repository maintainer is the proposed decision owner; future implementation
owners and capacity are unassigned. Revisit this document after each candidate is
delivered, rejected, or materially rescoped. Recheck source currency, current
skill boundaries, and evidence of recurring need before starting a later phase.

Record each disposition with its date, relevant revision, reason, remaining
uncertainty, and next gate. A deferred candidate may be dropped. Success means a
clearer useful workflow with maintained boundaries, passing deterministic
checks, and honest evidence, rather than reaching a target skill count.

When an owner requests a portfolio reassessment or material overlap is found,
also inspect **existing** skills, not just proposed additions. For each skill
in scope, compare its distinct trigger and output, demonstrated use (if
available), overlap with other skills, upkeep, and published compatibility
obligations. Record a reasoned **retain, simplify, consolidate, or propose
retirement** disposition with evidence, uncertainty, and a revisit condition.
Unknown usage is not proof of disuse; do not invent adoption metrics or prune
solely to reduce the skill count. An experiment can remain a documented idea
without becoming a shipped skill.

Retirement is a separate owner-approved change, not an automatic outcome of
reassessment. Before removing or combining a published skill, review consumer
compatibility, discovery and installation paths, references, bundled outputs,
migration/rollback needs, and the existing trust and validation contracts.
Do not create a scheduled review job or add a new process to ordinary tasks.
This is a practical application of [Design as a garden](https://justinjay.wang/design-as-a-garden/),
not a claim that the essay specifies engineering or compatibility policy.

The [current direction](#current-direction) records the latest decisions
and what would warrant revisiting them.

### Milestone disposition log

| Date | Milestone / disposition | Evidence and remaining uncertainty | Next gate |
| --- | --- | --- | --- |
| 2026-10-18 | M0 complete; `GO_TO_M1_PLANNING` | [Boundary specification](repository-orientation-boundary.md) at baseline `19f0bf09ff8a1f1224c45f865090e246f316dfd3` plus uncommitted roadmap documentation; inspected routing contracts and two synthetic examples support a distinct artifact. Demand and runtime effectiveness remain unmeasured. | Plan M1 against the specified requirements, contracts, and acceptance criteria, preserving its read-only and optional-workflow boundary. |
| 2026-10-18 | M1 planning complete; `READY_TO_IMPLEMENT` | [Five-step plan](repository-orientation-implementation-plan.md) traces all eight requirements and eleven acceptance criteria into authoring, contracts, integration, and verification. Implementation and gate results were unobserved at planning handoff. | Execute and verify the addition. |
| 2026-10-18 | M1 delivered; `IMPLEMENTED` | [Execution record](repository-orientation-implementation-plan.md#execution-record): 20 focused tests passed; full gate discovered 236 tests with one expected Windows-only skip, validated all nine skills, rebuilt the bundle, and passed parity. Scoped self-review found no actionable findings. Skill remains unreleased and runtime effectiveness unmeasured. | M2: scope architecture-decision against the existing specification/planning boundaries before authoring it. |
| 2026-10-18 | M2 delivered; `IMPLEMENTED` | [Development record](architecture-decision-development.md) at baseline `51950489682fbe304ca818b17a7e911e2f4bd7f6`: 19 focused tests passed; full gate reported 247 tests, 246 passed and one expected Windows-only skip; all ten skills validated and bundle parity passed. Scoped self-review found no actionable findings. Skill remains unreleased; model behavior and recurring demand remain unmeasured. | M3: scope threat-modeling against review and test-strategy boundaries before authoring it. |
| 2026-10-18 | M3 delivered; `IMPLEMENTED` | [Development record](threat-modeling-development.md) at baseline `d9d48b580f93f8421e237ec20522122a73e325d3`: 21 focused tests passed; full gate reported 256 tests, 255 passed and one expected Windows-only skip; all eleven skills validated and bundle parity passed. Scoped self-review found no actionable findings. The skill is unreleased; no model-behavior or security certification is claimed. | M4: reassess the proposed debug performance extension and retrospective demand; record build, extend, defer, or drop decisions against the extraction conditions. |
| 2026-10-19 | M4 delivered; EXTEND / DEFER / DEFER | [Specialist reassessment](specialist-reassessment.md) at baseline `8554932221064dd82c99404c468b85a8e531f43a`: 32 focused tests passed; the full gate reported 284 tests, 278 passed and six expected platform skips; all eleven skills validated and bundle parity passed. No recurring task evidence meeting extraction conditions was found in the bounded sources. | Maintain the extension and revisit extraction only with qualifying sanitized task evidence and a separately scoped request. No further standalone specialist is queued. |
| 2026-10-25 | Roadmap refresh complete; planning extension PROPOSED | [Delivery-handoff reassessment](roadmap-reassessment-2026-10-25.md) at `09f37e06e85499fff445cf0e8d583bf1d53e92c6`: twelve-skill boundary screen and recent merged delivery tasks support a conditional planning reference, with medium confidence and eight acceptance criteria. No implementation, measured savings, cross-project demand, or model behavior is established. | Accept the bounded behavioral proposal, then create its implementation plan. Do not expand execution/review/release authority or create a general operator automatically. |
| 2026-10-25 | Delivery-handoff planning complete; READY_TO_IMPLEMENT | [Four-step implementation plan](delivery-handoff-implementation-plan.md) at `1955752d86c8c5de47256da2de370ba52e67aa70` traces RM-AC01 through RM-AC08 to canonical authoring, fourteen planned decision cases, native test registration, documentation, and verification. No skill implementation or future check result is claimed. | Execute the bounded plan when separately requested; preserve the planning-only guide and adjacent authority boundaries. |
| 2026-10-25 | Delivery-handoff extension delivered; IMPLEMENTED / UNRELEASED | [Execution record](delivery-handoff-implementation-plan.md#execution-record) at baseline `3ac6a2795a0634e48c240a6e789071dd9a1f5f1d`: 34 focused tests and the full 465-test gate passed (459 passed, six expected Windows skips), all twelve specifications and bundle parity passed, and scoped review found no actionable findings. Fourteen cases are static contracts, not model or live-delivery certification. | Maintain the planning extension; release preparation/publication requires a separate scoped request. No broader operator or specialist is queued automatically. |
| 2026-10-26 | v1.13.0 delivery cycle complete; RETAIN PORTFOLIO | [Release record](release-v1.13.0.md) and [paired desktop report](compatibility.md#maintainer-reported-v1120-and-v1130-desktop-trials), baseline `2f56b54f893fd3d125ee6877a4d7d6e49ea546fc`, and thirteen passing baseline CI checks. Empty public open items and ten closed-PR metadata records establish no new unmet workflow in this bounded sample; no broader demand or model effectiveness is inferred. | No implementation is queued. Revisit an existing owner or deferred candidate when a concrete requested problem or qualifying authorized task evidence supplies its scope. |
| 2026-10-29 | v1.14.0 verified; NO IMPLEMENTATION QUEUED | [Release record](release-v1.14.0.md), updated installation pins, merged timeout-test fix, and thirteen passing [baseline CI jobs](https://github.com/BlizzardBlast/frey-skills/actions/runs/40871804460) at `6509fd0fbd9c4666043f49c74a24907be81c5fc7`. Public open issue and PR lists were empty; usage and desktop acceptance were not assessed. | Retain existing revisit conditions; scope future work from a concrete requested problem or qualifying authorized task evidence. |
| 2026-11-14 | v1.15.0 verified; pins updated | [Release record](release-v1.15.0.md), local CLI compatibility evidence, and thirteen passing [post-merge CI jobs](https://github.com/BlizzardBlast/frey-skills/actions/runs/43539530889) at `21f9a5fedc7af94aed5bedc3da59a1ab1085248f`. Public open issues and PRs were empty when inspected; usage and v1.15.0 desktop acceptance remain unassessed. | Revisit an existing workflow when a concrete requested problem or qualifying authorized task evidence supplies its scope. |
| 2026-11-20 | v1.15.0 desktop check reported; NO IMPLEMENTATION QUEUED | [Maintainer report](compatibility.md#maintainer-reported-v1150-desktop-check): a general manual plugin compatibility check passed for v1.15.0 at published commit `3d0bcb4264b17ae91be755c46c04ef7ba65536bd`. Individual checklist outcomes, the confirmed client build, and installation route were not supplied; usage demand remains unmeasured and no model behavior is certified. | Retain existing revisit conditions; the next input is a concrete requested problem or qualifying authorized task evidence, not another evidence-gathering pass. |
| 2026-12-13 | v2.0.0 consolidation | [Migration](migration-v2.md) preserved test planning and moved publication to a separate install. Old standalone copies can persist. | Revisit discovery if testing requests or maintainer installs break. |
| 2026-12-25 | v2.1.0 verified, retain portfolio | [Review](#portfolio-review) at `b1ed674` covers ten public skills and one maintainer skill. The routing evidence comes from one earlier Hermes run. | Check desktop discovery and rollback separately. Revisit skill changes when a concrete task shows a gap. |
