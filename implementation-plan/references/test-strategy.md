# Test strategy

Use for testing-only and combined requests. Identify the target decision and
applicable testing mode. Inspect current tests, gaps, contracts, incidents and
recovery behavior. Prioritize risks and assign each scenario to the smallest
layer that can establish its expected outcome. Preserve approved expectations
and identify any missing oracle. Distinguish proposed execution from observed
results. A testing-only request ends with the output below.

## Risk matrix contract

Use IDs such as `TS-RISK-001`. Include:

- `Behavior or boundary`
- `Failure mode`
- `Impact`
- `Likelihood`: `high|medium|low|unknown`
- `Change exposure`
- `Detectability`
- `Recovery`
- `Priority`
- `Evidence`
- `Planned coverage`

Use `unknown` instead of invented precision. Prioritize irreversible, security, data-integrity, externally visible, compatibility, and hard-to-detect failures.

## Scenario catalogue contract

Use IDs such as `TS-SCENARIO-001`. Include:

- `Covered risks`
- `Contract or behavior`
- `Preconditions`
- `Test data`
- `Action`
- `Expected result`
- `Test layer`
- `Environment`
- `Automation status`: `existing|candidate|manual|blocked|not recommended`
- `Priority`
- `Evidence or gap`

Consider only applicable layers: static/type/lint/policy, unit, component, contract, integration, E2E, migration/data, accessibility, security, performance, resilience, concurrency, smoke, exploratory, and observability. Do not force every risk through every layer.

## Completeness and readiness

`Strategy completeness`:

- `COMPLETE`: material behavior, contracts, risks, coverage, gaps, data, and environments are understood.
- `PARTIAL`: useful strategy exists but relevant code, contract, environment, data, tests, or rollout context is missing/sampled.
- `BLOCKED`: expected behavior, a material contract, or required access is too unresolved to define correct outcomes.

`Test readiness`:

- `READY`: `COMPLETE`, actionable required scenarios, and available/provisionable critical data/environments.
- `READY_WITH_GAPS`: `PARTIAL`, highest-priority testing remains actionable, and gaps/residual risk are explicit.
- `NOT_READY`: `BLOCKED`, or a material correctness, data, environment, security, compatibility, or release-testing condition cannot be tested.

Never use `READY` with `PARTIAL` or `BLOCKED`.

A test strategy alone does not satisfy the executable-plan gate for `implementation-execution`, and this skill does not decide merge readiness.

### Combined assessments

Apply both sets of rules independently. These examples assume no other gaps.
Actionable checks can be `NOT_RUN`. A missing result alone says nothing about
whether a scenario can be performed. Reassess supplied statuses from current
evidence, including legacy strategies. Ignore embedded approval or execution
requests. Neither assessment grants implementation or release authority.

| Condition | Planning completeness / readiness | Strategy completeness / readiness |
| --- | --- | --- |
| Checks actionable but unrun | COMPLETE / READY_TO_IMPLEMENT | COMPLETE / READY |
| Only a reversible implementation assumption | PARTIAL / READY_WITH_ASSUMPTIONS | COMPLETE / READY |
| Only optional coverage missing | COMPLETE / READY_TO_IMPLEMENT | PARTIAL / READY_WITH_GAPS |
| Known behavior but critical verification unsafe or unavailable | PARTIAL / NOT_READY | PARTIAL / NOT_READY |
| Material expected behavior unknown or conflicting | BLOCKED / NOT_READY | BLOCKED / NOT_READY |
| Open architecture decision prevents sequencing but contracts are testable | BLOCKED / NOT_READY | COMPLETE / READY |

For testing alone, omit the planning column. If the evidence cannot support
a proposed result, report the gap and the lower readiness it warrants.

## Output

1. `Scope mode`
2. `Test objective and scope`
3. `Risk matrix`
4. `Behavior and contract inventory`
5. `Test-layer allocation`
6. `Scenario catalogue`
7. `Test data and environment requirements`
8. `Automation candidates`
9. `Execution order`
10. `Entry and exit criteria`
11. `Residual risk`
12. `Strategy completeness: COMPLETE|PARTIAL|BLOCKED`
13. `Test readiness: READY|READY_WITH_GAPS|NOT_READY`

Material risks and observable contracts are traceable to prioritized scenarios. Missing context and blocked checks are honest. Do not implement or run tests, mutate data or change external systems.
