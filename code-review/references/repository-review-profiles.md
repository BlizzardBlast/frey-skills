# Repository Review Profiles

Use these profiles to decide which concerns are applicable. Include applicable concerns in the coverage matrix; mark irrelevant concerns `not applicable` with evidence.

## Frontend and accessibility

- State/query/route contracts, form validation, loading and error states, cache invalidation, hydration, and generated routes.
- Accessibility: semantic controls, labels, keyboard flow, focus management, color/contrast risk, ARIA correctness, and screen-reader-visible error feedback.
- Browser/runtime risks: bundle size, client/server boundaries, environment variables, and unsafe DOM insertion.
- Where a changed shared/list-heavy UI can affect interaction responsiveness, assess realistic data scale, main-thread/layout work, repeated updates and accessibility together; use [frontend interaction performance](frontend-interaction-performance.md) for evidence and metric distinctions. Do not require profiling of every component.

### Conditional user-facing UI quality

For changed user-facing layout, copy or visual states, inspect the affected task, established design system, authorized design references and relevant viewport/state variants. Do not expand a technical-only review into a redesign.

- Check whether visual hierarchy, grouping, labels and emphasis help users understand the current state and complete the primary task. Flag redundant containers, decorative metadata or icons, and competing emphasis only where they obscure meaningful information, impair navigation or violate established design constraints.
- Trace visible status indicators and animations to actual state transitions. Flag unsupported success, verification, progress or connectivity claims; preserve meaningful persistent status and required feedback.
- Check copy against actual behavior and user terminology. Flag implementation jargon or repeated instructions only when they confuse the task. Suggest changes that preserve technical or privacy information users need to make an informed decision.
- Prefer the established palette, typography, components and motion conventions. Gradients, cards, badges, icons and expressive styles are not defects by themselves; do not substitute another fashionable aesthetic or impose personal taste.
- Inspect available rendered evidence for relevant viewport sizes and states (including loading, empty, error and success where applicable); check responsive hierarchy, accessibility and reduced-motion behavior alongside functional correctness. Use source evidence for directly provable issues. Do not claim screenshots, interaction checks or usability tests were performed when unavailable; mark material missing evidence `partial` under the existing completeness rules. Do not require new tooling or universal screenshot checks.
- Tie each actionable finding to a concrete task impact, misleading state, accessibility problem or design-system/requirement violation, with a focused verification step. Do not block on preference or claim measured usability improvement without comparable evidence.

Example decisions: a decorative gradient consistent with the approved design and without observed harm is not a finding; an always-successful sync badge that contradicts a reachable failure state is a correctness finding; unavailable screenshots alone do not make a source-only copy change partial when all material claims can be verified from source.


## Backend and API

- Request validation, authz/authn, tenancy, rate limits, idempotency, error status semantics, pagination, and compatibility.
- Background jobs, queues, retries, timeouts, cancellation, and partial failure behavior.
- Observability that helps triage without leaking secrets or PII.

## Database and migrations

- Migration ordering, locks, backfills, default values, constraints, rollback safety, and old/new app compatibility.
- Query plans, indexes, N+1 risks, transaction boundaries, and data retention/privacy.

## Monorepo and toolchain

- Workspace boundaries, package exports, generated artifacts, path aliases, task pipelines, cache keys, lockfiles, and cross-package API drift.
- Test runner, linter, formatter, type checker, codegen, and build reproducibility.

## CI and release

- Required checks, artifact publishing, environment scoping, secrets, deployment gates, feature flags, rollback, and versioning.
- Flaky or skipped checks that reduce confidence in the requested review scope.

## Dependencies and supply chain

- New or upgraded packages, licenses, transitive risk, abandoned packages, install scripts, native bindings, and bundle/runtime footprint.
- Pinning strategy and compatibility with supported runtimes.

## Docs and dead code

- Public docs, changelogs, examples, comments, generated docs, stale flags, unused exports, and unreachable branches.
- For material claims about implemented behavior, commands, compatibility or release status, check current code, configuration, tests and relevant execution/release evidence; an accepted ADR is not proof of implementation. For intended architecture or policy, verify decision acceptance independently and distinguish proposed guidance, accepted intent and implementation gaps. Mark unsupported claims; a passing Markdown/link check or AI-generated explanation is not factual verification.
- Check that readers and agents can identify the authoritative version. Flag conflicting or stale copies of policies, instructions and architecture guidance; distinguish canonical sources from generated or exported artifacts rather than maintaining independent versions.
- When discoverability is material, inspect semantic headings, actual lists/tables, specific section titles and usable references—not just appearance or syntactically valid links. Apply this only to relevant documents; do not demand a new format or impose cosmetic rewrites.
- Treat docs/dead-code findings as actionable when they can mislead users, hide risk, or keep obsolete behavior alive.
