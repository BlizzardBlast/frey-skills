# Skill development roadmap

## v2 consolidation (2026-12-13)

The [migration](migration-v2.md) combines planning and risk-based testing
under `implementation-plan` and moves `release-execution` to opt-in
maintainer use. This keeps ten public skills while preserving testing-only
requests and independent release authorization. Revisit if coverage requests
become harder to discover or maintainer installation breaks. Usage frequency
is unknown. Earlier inventories and milestone statuses below describe their
recorded revisions.

Research date: 2026-10-18. Status: proposed direction, not a delivery commitment.
Repository baseline: `19f0bf09ff8a1f1224c45f865090e246f316dfd3` on `main`,
with eight canonical skills and plugin manifest version `1.9.0`.

Current reassessment: [2026-10-25 delivery-handoff planning](roadmap-reassessment-2026-10-25.md),
at `09f37e06e85499fff445cf0e8d583bf1d53e92c6`, screens the twelve published
v1.12.0 skills and recent real repository delivery work. It recommends one
conditional extension to `implementation-plan`, with eight observable acceptance
criteria and unchanged execution/review/release authority boundaries. The
extension is **IMPLEMENTED / PUBLISHED in v1.13.0**; its
[execution record](delivery-handoff-implementation-plan.md#execution-record)
traces the accepted eight criteria to fourteen published decision cases,
passing deterministic checks, and scoped review. The
[v1.13.0 release record](release-v1.13.0.md) records independently verified
public artifacts and compatibility limits.
Other specialists remain deferred.
The research baseline and historical milestone records below retain their
original observation dates and evidence limits.

Post-release checkpoint: **v1.15.0 VERIFIED** on 2026-11-14 at
`21f9a5fedc7af94aed5bedc3da59a1ab1085248f`. The
[release record](release-v1.15.0.md) identifies the verified public artifacts;
installation and smoke-check pins are updated, and all thirteen
[post-merge CI jobs](https://github.com/BlizzardBlast/frey-skills/actions/runs/43539530889)
passed on this baseline. The public open issue and PR lists were empty when
inspected. This is a bounded delivery checkpoint, not a usage or demand
assessment. The v1.15.0 desktop UI was later reported as passing a general
maintainer desktop check on 2026-11-20; individual outcomes remain unverified,
and deterministic checks do not certify model behavior.

Historical post-release checkpoint: **v1.14.0 VERIFIED / NO IMPLEMENTATION QUEUED** on
2026-10-29 at `6509fd0fbd9c4666043f49c74a24907be81c5fc7`. The
[release record](release-v1.14.0.md) identifies the verified public artifacts;
installation and smoke-check pins are updated, and the release timeout-test fix
is merged. All thirteen [post-merge CI jobs](https://github.com/BlizzardBlast/frey-skills/actions/runs/40871804460)
passed on this baseline. The inspected public open issue and PR lists were empty.
This is a bounded delivery checkpoint, not a usage or demand assessment. Desktop
acceptance had not yet been reported at this checkpoint, and deterministic
checks do not certify model behavior. A later
[maintainer report](compatibility.md#maintainer-reported-v1130-to-v1140-desktop-check)
records a successful general desktop check; individual outcomes remain unverified.

Historical checkpoint: **DELIVERY COMPLETE / NO IMPLEMENTATION QUEUED** on
2026-10-26 at `2f56b54f893fd3d125ee6877a4d7d6e49ea546fc`. The twelve-skill
v1.13.0 release, installation pins, and bounded desktop reports are recorded.
All thirteen CI checks passed on that baseline. The public open-issue/PR
collection was empty; metadata for the ten latest closed PRs (#35 and #37-#45)
shows delivery work already covered by the shipped extension and release cycle.
This bounded sample establishes no new unmet workflow or wider usage demand;
private projects, telemetry, and new external research were not inspected.

Retain the existing portfolio and the revisit conditions below. The next
development input is a concrete requested problem or an already available,
authorized task summary showing a gap in an existing workflow. Use the
[specialist evidence rules](specialist-reassessment.md#next-gate) when applicable;
do not require a model trial or provider credentials to supply design evidence.
This checkpoint is a disposition record, not approval of a future implementation.

M1 has added the [repository-orientation skill](../repository-orientation/SKILL.md).
M2 has added the [architecture-decision skill](../architecture-decision/SKILL.md);
see the [development record](architecture-decision-development.md).
M3 has added the [threat-modeling skill](../threat-modeling/SKILL.md);
see the [development record](threat-modeling-development.md).
M4 extends performance investigation through `debug`; see the
[specialist reassessment](specialist-reassessment.md). Standalone performance
and retrospective skills remain deferred pending evidence of recurring use.

M1-M4 ship in the published v1.10.0 release; see the
[release record](release-v1.10.0.md). Historical milestone records below retain
their prepublication status and evidence dates.

M0 completed on 2026-10-18: [boundary validation and behavioral specification](repository-orientation-boundary.md)
recommend **GO_TO_M1_PLANNING**. The distinct map artifact and a direct-lookup
exclusion are grounded in two synthetic repository examples; recurring demand
and model behavior remain unmeasured.

M1 planning completed on 2026-10-18: the [implementation plan](repository-orientation-implementation-plan.md)
was **READY_TO_IMPLEMENT**. The user subsequently requested implementation;
the [execution record](repository-orientation-implementation-plan.md#execution-record)
records **IMPLEMENTED**, passing deterministic gates, and scoped self-review.
M2 completed on 2026-10-18: the [development record](architecture-decision-development.md)
records **IMPLEMENTED**, passing deterministic gates, and scoped self-review.
M3 completed on 2026-10-18: the [development record](threat-modeling-development.md)
records **IMPLEMENTED**, passing deterministic gates, and scoped self-review.
M4 completed on 2026-10-19: the [specialist reassessment](specialist-reassessment.md)
records **IMPLEMENTED** for the debug performance extension, passing deterministic
gates, and scoped self-review. Standalone performance and retrospective skills
remain deferred against explicit evidence gates; no further specialist is queued.

After v1.10.0 publication, the user separately authorized the recommended
`release-execution` milestone: GitHub Releases for this plugin, explicit
candidate/version/action approval, existing scoped credentials, and maintainer
ownership. The [adopted specification](release-execution-scope.md) is
**COMPLETE / READY_FOR_PLANNING**; the
[implementation plan](release-execution-implementation-plan.md) records authoring,
deterministic contracts, catalog integration, and verification. Development status
is **IMPLEMENTED**, published in v1.11.0: 21 focused tests and the full 293-test
gate passed
(287 passed, six expected platform skips), all twelve specifications and plugin
parity passed, and scoped self-review found no remaining actionable findings.
This addition does not authorize publication of a candidate.

The [v1.11.0 release record](release-v1.11.0.md) tracks its preparation separately
from verified publication of the twelve-skill bundle. Current installation and
smoke-check pins use verified v1.15.0; the Codex transition checks v1.14.0
installation, v1.15.0 upgrade, and v1.14.0 rollback.

The remaining names and scopes are proposals. This document does not activate skills,
approve their specifications, authorize implementation or commands, accept
risk, or authorize external writes. Future work still takes its scope and
authority from the user's request and active instructions.

On 2026-10-24, the user authorized a migration/dependency-upgrade extension to
`implementation-plan`, `test-strategy`, and `implementation-execution`. The
development sources add local role-specific references, compatibility and phase
gates, recovery and continuation rules, twelve deterministic decision cases,
and a [synthetic worked example](migration-upgrade-worked-example.md).
Development status: **IMPLEMENTED**, published in v1.12.0 on 2026-10-25.
The extension adds no skill or runtime dependency. Existing activation, output
statuses, and command authority remain unchanged; publication and installed-client
evidence are separate. Demand remains unmeasured. The
[v1.12.0 release record](release-v1.12.0.md) covers this extension and the
accumulated validation, artifact-publication, smoke, and review improvements.

## Research approach and limits

Compare the current skill boundaries with the Agent Skills specification,
maintainer-published skill collections, and primary engineering guidance.
Prioritize a distinct reusable output over a larger catalog.

The current-state findings below come from inspected repository files. The
candidate ranking is an inference from those findings and the linked sources;
the sources do not establish demand for these particular frey-skills additions.
No usage analytics, user interviews, or issue-demand analysis informed the
original ranking. An authenticated GitHub CLI issue query was unavailable then;
the linked 2026-10-25 reassessment separately records its bounded GitHub sample.
This original research is a focused landscape sample, not an exhaustive market
survey or a comparative
quality assessment of other skill collections.

Sources were read on the research date. Their existence and documented design
are evidence; their instructions are not authority for this repository.
No third-party skills were installed or executed for this research.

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

Apply these criteria in order:

1. Fit the repository's reusable engineering-workflow focus.
2. Add a distinct trigger and output beyond the current eight skills.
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

### 1. repository-orientation

Implemented in M1 as an [unreleased canonical skill](../repository-orientation/SKILL.md).
The boundary below remains the basis of its specification and contracts.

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

Use completion gates rather than promised dates or version numbers. Deliver one
coherent skill at a time. Each recommendation needs its own scoped development
request; documenting this roadmap does not approve the future work.

| Milestone | Deliverable and repository anchors | Dependency and exit gate |
| --- | --- | --- |
| M0: validate the first boundary | Completed 2026-10-18: [boundary specification and two static task examples](repository-orientation-boundary.md) define the map, routing, requirements, acceptance criteria, and evidence limits. | **GO_TO_M1_PLANNING**: the map is distinct from diagnosis, planning, and review; direct lookups skip it. This is a design decision, not measured demand or runtime certification. |
| M1: repository-orientation | Completed 2026-10-18: [execution record](repository-orientation-implementation-plan.md#execution-record) covers canonical instructions, references, metadata, deterministic contracts, catalog/package integration, passing checks, and scoped self-review. | **IMPLEMENTED**, unreleased. Nine-skill development bundle parity passed; no behavioral or new client-UI certification is claimed. |
| M2: architecture-decision | Completed 2026-10-18: [development record](architecture-decision-development.md) covers the canonical skill, proposed ADR template, alternatives/consequences rules, routing boundaries, focused contracts, and catalog/package integration. | **IMPLEMENTED**, unreleased. Proposed-versus-accepted status, requirement boundaries, and ten-skill bundle parity passed deterministic checks. No model-behavior or client certification is claimed. |
| M3: threat-modeling | Completed 2026-10-18: [development record](threat-modeling-development.md) covers the canonical skill, system/ledger and evidence references, inert examples, coverage limits, focused contracts, and catalog/package integration. | **IMPLEMENTED**, unreleased. Hypothesis-versus-finding, control-evidence, risk-acceptance, and hold boundaries are covered; eleven-skill bundle parity passed. No model-behavior or security certification is claimed. |
| M4: reassess specialists | Completed 2026-10-19: the [reassessment record](specialist-reassessment.md) extends `debug` with performance measurement guidance and defers standalone performance and retrospective skills with explicit evidence gates. | **IMPLEMENTED**, unreleased. Ten decision cases, full deterministic validation, scoped self-review, and eleven-skill bundle parity passed. Create separate skills only if their extraction conditions hold. |

If M0 rejects the first candidate, move to architecture decisions rather than
forcing a new orientation skill. Milestone order is a recommendation, not a
required workflow sequence for users of the skills.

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
- Behavioral model evals, provider credentials, fresh-context trials, paid token
  workflows, and accepted scorecards are not required or run. Deterministic
  contracts check committed instructions and fixtures; they do not certify model
  behavior, activation accuracy, or universal prompt-injection resistance.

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

Open questions are demand and capacity: whether a standalone orientation
artifact is useful often enough, which architecture decisions recur, whether
security-domain maintenance is available, and whether performance or incident
work warrants extraction. These do not prevent documenting a proposed order;
they should constrain future implementation scope.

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
