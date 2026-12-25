# Changelog

Entries describe versioned repository changes. The GitHub Releases page records
which versions have actually been published. Skill activation, structured
output fields, and trust contracts are unchanged in 1.8.1 and 1.8.2.

## Unreleased

- Pin installation and archive checks to verified `v2.1.0` and use `v2.0.0`
  as the upgrade and rollback baseline. Align `scripts/smoke_release.py`
  with `scripts/build_plugin.py` so published plugin archive verification
  excludes `<skill>/evals/`.

## [2.1.0] - 2026-12-24

- Optimize eight canonical skills for lower token and cost overhead while
  preserving activation rules, structured output contracts, and unchanged
  content-trust boundaries: `architecture-decision`, `code-review`,
  `threat-modeling`, `implementation-plan`, `change-specification`,
  `iterative-self-review`, `release-readiness`, and
  `maintainer/release-execution`. Each optimization gates reference reads to
  triggered edge cases, batches initial read-only inspection, inlines
  critical decision rules where required, and tightens non-repetitive output.
  [#88](https://github.com/BlizzardBlast/frey-skills/pull/88),
  [#89](https://github.com/BlizzardBlast/frey-skills/pull/89),
  [#90](https://github.com/BlizzardBlast/frey-skills/pull/90),
  [#91](https://github.com/BlizzardBlast/frey-skills/pull/91),
  [#92](https://github.com/BlizzardBlast/frey-skills/pull/92),
  [#94](https://github.com/BlizzardBlast/frey-skills/pull/94),
  [#96](https://github.com/BlizzardBlast/frey-skills/pull/96),
  [#98](https://github.com/BlizzardBlast/frey-skills/pull/98)

- Add unified `<skill>/evals/` directories and machine-validated `version: 2`
  scorecards for all eleven canonical skills, exclude `<skill>/evals/` from
  generated plugin bundles in `scripts/build_plugin.py`, and document
  recorded `deepseek-flash` / `hermes-agent` behavioral evaluations, routing
  results, and five rejected optimization candidates in `docs/evaluations.md`.
  Deterministic CI validates scorecard schema consistency without running
  live model trials or claiming universal model certification.
  [#93](https://github.com/BlizzardBlast/frey-skills/pull/93),
  [#95](https://github.com/BlizzardBlast/frey-skills/pull/95),
  [#97](https://github.com/BlizzardBlast/frey-skills/pull/97),
  [#99](https://github.com/BlizzardBlast/frey-skills/pull/99)

- Pin installation and archive checks to verified `v2.0.0`. Keep `v1.16.0`
  as the upgrade and rollback baseline. Check standalone migration across
  both releases and avoid reusing the candidate version's cache in Codex
  checks.
  [#87](https://github.com/BlizzardBlast/frey-skills/pull/87)

- Keep the ten-skill public plugin inventory (`eleven` authored canonical
  skills including `maintainer/release-execution`) and all existing
  content-trust and authorization boundaries unchanged.

## [2.0.0] - 2026-12-13

- **Breaking change**. Use `implementation-plan` for testing alone or
  together with implementation sequencing. Retire the separate `test-strategy`
  entry point and update the testing starter prompt. Preserve independent
  readiness results and all required verification.
- Move `release-execution` out of the public plugin into explicit maintainer
  installation. See [migration and rollback](https://github.com/BlizzardBlast/frey-skills/blob/v2.0.0/docs/migration-v2.md). Validate
  all eleven authored skills and distribute the ten public ones.
- Simplify catalogue checks, optional evaluation guidance and test imports.
  Exercise standalone discovery and upgrades from the published version.
- Preserve the three-pass review and remediation limit across handoffs.
  Add capability-aware tool selection, exact evidence requirements and
  conditional frontend review guidance.
- Pin installation and archive checks to verified v1.16.0 and use v1.15.0
  as the Codex upgrade and rollback baseline.

## [1.16.0] - 2026-12-04

- Extend `code-review` 1.6.0 with cross-change consistency checks for shared
  rules, helpers, generators, and repeated migrations. Use confirmed repeat
  findings to focus the next scoped verification pass.
  [#77](https://github.com/BlizzardBlast/frey-skills/pull/77),
  [#79](https://github.com/BlizzardBlast/frey-skills/pull/79)

- Extend `iterative-self-review` 1.5.0 with checks for partial effects,
  classification boundaries, and material parity. A finding stays unresolved
  or blocked when material verification is missing or fails. The three-pass
  budget still applies.
  [#79](https://github.com/BlizzardBlast/frey-skills/pull/79)

- Extend `implementation-plan` 1.8.0 with conditional design-reference
  handoff. Identify the governing version, map decisions to affected states
  and acceptance criteria, and carry forward visual, functional, and
  accessibility verification. Material reference conflicts or missing evidence
  use the existing readiness rules.
  [#78](https://github.com/BlizzardBlast/frey-skills/pull/78)

- Extend `test-strategy` 1.6.0 with independent parity evidence for material
  behavior-preserving rewrites and language translations, including when public
  APIs and dependencies stay the same. Add conditional guidance for planning
  human usability evidence separately from scripted verification.
  [#75](https://github.com/BlizzardBlast/frey-skills/pull/75),
  [#76](https://github.com/BlizzardBlast/frey-skills/pull/76)

- Add a conditional `test-strategy` profile for systems whose behavior depends
  on model calls or agent actions. Plan independent scoring, authorized
  handoffs, repeated observations, point-in-time isolation where applicable,
  and matched comparisons of configuration or agent workflows.
  [#74](https://github.com/BlizzardBlast/frey-skills/pull/74)

- Extend `threat-modeling` 1.1.0 with AI inference supply-chain and delegated
  action boundaries. Trace onward data flows, recipient-specific authority,
  and controls that contain model-selected tool actions.
  [#73](https://github.com/BlizzardBlast/frey-skills/pull/73)

- Skip the full CI matrix while a pull request is in draft. Marking it ready
  starts the matrix. Cancel superseded pull-request runs and keep manual
  dispatches independent.
  [#71](https://github.com/BlizzardBlast/frey-skills/pull/71)

- Pin installation and archive checks to verified `v1.15.0` and use `v1.14.0`
  as the Codex upgrade and rollback baseline. Record the maintainer-reported
  `v1.15.0` desktop check separately, with individual checklist results
  still untested.
  [#69](https://github.com/BlizzardBlast/frey-skills/pull/69),
  [#72](https://github.com/BlizzardBlast/frey-skills/pull/72)

- Keep the twelve-skill inventory and existing content-trust and authorization
  boundaries. The deterministic contracts cover the changed instructions.

## [1.15.0] - 2026-11-13

- Extend `debug` 1.5.0 with conditional coding-agent latency diagnostics:
  distinguish observable timing stages, overlapping work, tool definitions and
  results, and full-task outcomes. Preserve read-only authority and privacy;
  synthetic cases and deterministic contracts do not measure model behavior or
  establish a performance improvement.

- Extend `code-review` 1.5.0 with an optional agentic architecture assessment,
  a versioned criteria catalog, and a local structural validator. Load it only
  for an explicit assessment or in-scope agent-specific risks; ordinary review
  decisions and trust boundaries remain unchanged. Validation does not certify
  cited evidence or system safety.

- Extend `implementation-plan` 1.7.0 with conditional guidance comparing
  selective point lookups and analytical scans, including workload-specific
  measurement, existing data layouts, and reuse tradeoffs. It adds no storage
  migration, benchmark requirement, or execution authority.

- Keep Python 3.9 repository validation on Ubuntu 24.04, where its runtime is
  available, while Python 3.12 continues on the latest Ubuntu runner.

- Add conditional public-web-renderer migration parity to `test-strategy`: old/new
  URL, status, crawler-visible metadata, browser behavior, rollout/fallback and
  lab-versus-field evidence. Preserve approved deviations, safe test boundaries
  and existing readiness statuses; add two static cases and contract checks.
  Inspired by [X Engineering's rebuild](https://blog.x.com/en/engineering/rebuilding-the-global-town-square-from-scratch).
  Route same-framework web migrations explicitly, preserve general migration
  guidance outside the conditional section, and align readiness cases with
  the parent skill contract. No new skill, tool, dependency, CI workflow,
  live probe, or model trial.

- Clarify conditional outcome/criteria mismatch refinement in `change-specification`:
  distinguish independently observed failures, omissions in authorized goals,
  explicit current-user changes, third-party suggestions,
  unresolved conflicts, and unverified reports before changing criteria.
  Preserve previous evidence and readiness rules, and add deterministic
  scenario-contract assertions. The skill remains read-only; no behavioral
  model evaluation was run.

- Extend `test-strategy` 1.5.0 with conditional Git-backed state and multi-agent
  ref consistency testing guidance, inspired by OpenAI's Pando design:
  same-ref contention, cross-ref reads, lost acknowledgments, reachable
  objects and deterministic interleavings. Add six static decision cases
  and contract coverage. No Git server, runtime changes, execution
  authority, external tests, CI expansion, or model behavior claim.

- Record the maintainer's successful v1.13.0-to-v1.14.0 desktop check as
  reported evidence; retain unreported individual observations as unverified.

- Pin installation and archive smoke checks to verified v1.14.0 and move the
  Codex upgrade/rollback baseline to v1.13.0. Record public artifact and local
  CLI evidence separately from the then-untested v1.14.0 desktop compatibility.

## [1.14.0] - 2026-10-28

- Add conditional, source-first security-vulnerability triage to `code-review`: trace real trust-boundary outcomes, actively challenge suspected findings, separate supported claims from unverified and rejected candidates, and state independent-verification limits. Reuse existing coverage and review decisions; no new skill, dependency, execution authority, CI gate, or multi-agent requirement.

- Extend `code-review` 1.4.0 with a conditional frontend interaction-performance
  reference covering high-cardinality UI, accessibility, meaningful measurement,
  and the distinction between main-thread timings and field INP. Only material
  performance risks or claimed speedups require measurement evidence; normal
  frontend reviews have no blanket benchmark gate. Add three documented
  decisions and deterministic contract tests. Preserve read-only review
  authority, severity rules, and optional model-evaluation boundaries. No new
  CI workflow or dependency and no behavioral model trials.

- Add evidence-backed PR re-review convergence guidance to `code-review`: reconcile prior and current snapshots, verify earlier findings, inspect deltas in behavioral context, retain full review for changed risk or explicit request, and flag non-convergent loops without conflating the remediation pass limit. Include synthetic new-regression/missing-baseline evaluations and static contract coverage; no automatic reviews, CI gates, approval, or lesson promotion.

- Extend `architecture-decision` to 1.1.0 and `implementation-plan` to 1.6.0
  with conditional human-readable decision briefs and evidence-backed architecture
  deliberation with confidence bases, falsifiers, and safe deferred questions.
  Extend `implementation-execution` to 1.5.0 with situated replanning while
  preserving independent permission/security stops;
  harden macOS process-group cleanup and add regression coverage. Preserve
  existing skill output/status contracts, approvals, and read-only boundaries.

- Extend `iterative-self-review` to 1.4.0 with conditional fresh-context
  handoffs for stalled and resumed remediation. Load guidance on incoming
  handoffs before edits, map unverified pass history to `Final status: BLOCKED`,
  mark obsolete checks stale, and retain the existing three-pass and privacy
  boundaries. Distinguish first repairs of review-only issue ledgers from
  resumed remediation with uncertain pass history; add sixteen normative
  decision cases and deterministic contract coverage. No automatic agent
  reset, dependencies, or model trials.

- Document conditional storage/workload reliability planning inspired by OpenAI Habitat engineering Parts I and II: bounded operations, isolation/backpressure, cache consistency, replay safety, measured tradeoffs, and explicit no-premature-infrastructure cases. Add seven static decision cases and regression tests, and keep architecture-decision independently usable. Preserve skill activation, output, trust, and execution-authority boundaries; add no dependencies or automation.

- Close the v1.13.0 roadmap delivery cycle, correct the shipped delivery-handoff
  status, and retain the twelve-skill portfolio pending a concrete requested
  problem or qualifying task evidence. Preserve deferred specialist gates.

- Record the maintainer's successful desktop trials of v1.12.0 and v1.13.0 on
  2026-10-26 as reported general-use evidence. Keep individual checklist
  outcomes and installed-byte verification unverified.

- Pin installation examples and source/archive smoke checks to verified public
  v1.13.0 at `b6570ef81cacfb8a4f3f1f3ea0da5764c1417a41`. Move the Codex
  install/upgrade/rollback baseline to v1.12.0 and record publication and
  compatibility evidence separately from historical candidates and desktop UI.

## [1.13.0] - 2026-10-25

- Preserve output-limit failures when a POSIX process exits between the initial
  cleanup poll and group signal. Reap and retry that confirmed race once while
  retaining genuine permission failures, descendant cleanup, and bounded waits.
- Extend `implementation-plan` 1.5.0 with conditional, independently packaged
  PR delivery-handoff guidance, a synthetic fragment, fourteen decision cases,
  and eight deterministic contracts. Preserve ordinary plans, existing modes
  and outputs, explicit external-write authority, and adjacent workflow boundaries.
- Record the delivery-handoff implementation plan: four anchored steps, eight
  accepted criteria, fourteen planned decision cases, and deterministic
  verification. The planning record precedes the separately recorded execution.
- Reassess the twelve-skill roadmap against recent repository delivery work.
  Propose conditional PR delivery-handoff guidance in `implementation-plan`,
  with eight acceptance criteria and preserved authority boundaries; no skill
  implementation or new operational workflow is included in the reassessment.
- Pin installation examples and source/archive smoke checks to verified public
  v1.12.0 at `db98a6aa539c8b00d04faea1a191a0a5feb2be28`. Move the Codex
  install/upgrade/rollback baseline to v1.11.0 and record public release evidence
  separately from historical local candidates and desktop acceptance.
- Record the maintainer's successful v1.12.0 desktop trial as a general-use
  report; individual desktop checklist outcomes remain unverified.

## [1.12.0] - 2026-10-24

- Extend `implementation-plan`, `test-strategy`, and `implementation-execution`
  with independently packaged migration/dependency-upgrade references,
  compatibility and recovery gates, bounded continuation, a synthetic worked
  example, and twelve deterministic decision cases. Existing activation,
  output statuses, and command-authority boundaries remain unchanged.
- Add optional, local paired review-efficiency measurement with privacy-limited numeric aggregates and explicit quality safeguards; document evidence-based finding-to-prevention decisions (no new required model evals).
- Recognize CI-time, tool-call, and repeated-read savings in the comparator's summary; reject counters above the documented numeric limit with a controlled validation error.
- Reject excessively nested aggregate JSON with a controlled validation error instead of a traceback.

### Fixed

- Literal HTML examples containing reopened comments preserve genuine following
  links, anchors, catalogs, trust prose, and release sections. Shared HTML state
  remains synchronous across Python patch versions; closing tails retain Markdown
  context and duplicate-release checks while comment-contained closers stay inert.
- Markdown visibility settles against visible reference definitions, rechecking
  retained comment tails and literal HTML after hidden definitions disappear.
  Hidden image definitions cannot expose example links, headings, catalogs,
  trust obligations, or release sections; original path evidence stays intact.
- Comment masking preserves real HTML around attribute markers and between
  successive comments, retaining full-document reference context for closing
  tails, quote scopes, literal guards, and original path-hygiene evidence.
- Hidden HTML and reopened-comment link/image destinations and reference
  definitions retain missing-file and escaping-path checks as literal source.
- Genuine headings retain inline HTML text in fragment slugs and duplicate
  suffixes, resolving heading labels against visible reference definitions.
- Quoted raw-text HTML no longer suppresses heading or explicit HTML anchors
  after the quote, including nested quoted examples.
- Shared Markdown visibility excludes literal HTML examples from all four skill
  inventories, links, images, and reference definitions before resolving visible
  links, while retaining explicit HTML anchors and original path-hygiene checks.
- Comment masking preserves parser line maps with Unicode line separators,
  retaining release-section boundaries, duplicate detection, and original notes.
- Trust prose, anchors, links, catalog inventories, and release headings share
  reopened-comment visibility checks. Hidden content and reference definitions
  cannot satisfy visible documentation requirements; real content after closure
  and literal source-reference checks remain intact.
- Bundle validation accepts safe parent-directory segments through its CLI and
  API while rejecting linked components before collapsing `..` or reading files.
- Release-note parsing preserves Markdown code and escaped tags after reopened
  comments close, including literal comment markers, while retaining real section
  boundaries and duplicate-version checks. Active reopened comments remain excluded.
- Trust-prose validation and release preparation share literal HTML tracking,
  excluding title contents and inline-opened examples while restoring genuine
  sections after closing tags. Invalid example-only notes preserve prior artifacts.
- Release preparation reuses the pinned CommonMark parser for section boundaries,
  excluding HTML examples after reference definitions and empty lists. Its tests
  now run in the repository gate; standalone plugin checks retain their
  standard-library-only dependencies.
- Markdown anchor validation excludes textarea/title contents on older Python
  patch releases while retaining anchors on the containers and after their closers.
- Release-note parsing distinguishes inline HTML from block HTML, preserving
  following release boundaries and duplicate-version checks.
- Trust-prose validation ignores unmatched literal-container closing tags and
  restores prose only after closing a matching container.
- POSIX subprocess cleanup reaps exited leaders before signalling their groups,
  preserving output-limit errors on macOS without ignoring permission failures.
- Release-note parsing keeps literal and escaped HTML-comment markers from hiding
  following sections or duplicate versions.
- Trust-prose validation excludes textarea contents across block and inline HTML
  tokens on supported Python patch releases, including containers opened before
  the trust heading.
- Review-context collection includes changed submodule pointers and dirty
  submodule worktrees despite Git or `.gitmodules` ignore settings in every mode.
- Release-note extraction retains section boundaries and duplicate-version checks
  after URI autolinks.
- Markdown fragment validation accepts HTML `name` targets only on anchor elements,
  while retaining `id` targets on all elements.
- Release preparation reads real changelog sections, rejects duplicate versions
  and invalid calendar dates, and preserves fenced examples in release notes.
- Skill Markdown links accept anchors, encoded paths, and reference syntax through
  the shared link validator while literal file references retain their checks.
- Semantic-version checks now require ASCII digits, rejecting Unicode decimal
  digits before release packaging.
- JSON scorecards without their eval definition now fail validation; skills with
  no JSON scorecards, including README-only directories, remain valid.
- Documentation inventories use parsed Markdown entries, accepting reference
  links and rendered headings while rejecting comment/code-only catalogs and
  duplicate entries. The intentional directory-tree code block remains supported.
- Repository validation rejects JSON `null` eval definitions instead of
  silently bypassing eval and dependent scorecard checks.
- Repository validation reports non-string frontmatter keys and malformed
  scorecard enum values as diagnostics without aborting later checks.
- Release downloads require HTTPS before opening the initial URL or following
  any redirect, including chains that return to HTTPS after an HTTP hop.
- Bundle parity reads current bytes on every validation, including repeated
  release preparation after changes that preserve file size and modification time.
- Release preparation rejects linked changelog and manifest inputs, including
  linked manifest parents, before reading release metadata or touching outputs.
- Bundle validation now shares the builder's symlink/junction guard and rejects
  linked roots, ancestors, and descendants in bundles and canonical skill trees
  before parity reads.
- Trust-prose checks track literal HTML containers across block and inline
  tokens in one full-document pass, including containers opened before the trust
  heading, excluding code examples while restoring prose after closing tags.
- Codex metadata RPC output is rechecked after reads and owned-process cleanup,
  so a final response cannot bypass the stdout/stderr size limits.
- Markdown validation now uses a pinned CommonMark parser for balanced link
  destinations, escaped/indented examples, rendered heading labels, comments,
  and closed mapping frontmatter. The repository gate also checks required
  trust rules in actual section prose while plugin contracts stay dependency-free.
- Smoke commands bound stdout/stderr output and reuse the Codex process-tree
  supervisor for cleanup after output failure, timeout, or an early parent exit.
- CI actions are pinned to verified official-repository commit SHAs, and both
  validation dependency sets include exact transitive runtime pins.

- Bundle and release artifact publication now retain prior outputs for rollback,
  serialize cooperating writers, and preserve recovery backups after an
  incomplete rollback instead of losing bundles or mixing ZIP/checksum versions.
- Installation smoke child processes receive an explicit environment allowlist
  and disposable application-data paths, excluding inherited credentials and
  interpreter, proxy, and Git command injection settings.
- Codex compatibility CI now also builds and tests the checkout candidate using
  the existing isolated discovery, upgrade, rollback, ownership, and byte checks.
- Release ZIP entries use platform-independent relative POSIX ordering, and
  text checkouts use LF; raw reproducibility still depends on Python/zlib versions.
- Repository validation now checks local Markdown targets/anchors and all skill
  catalog inventories. Corrected the roadmap's current published-skill wording.

### Changed

- Code review maps changed behavior to invariants, consumers, and boundary-case
  evidence before batching findings. Review completeness describes coverage,
  not exhaustive defect detection. Risk tiers and optional read-only pattern
  audits retain existing severity, authorization, and approval boundaries.
- Iterative self-review verifies selected root causes, related variants, and
  repair-induced regressions before resolution. Compatible fixes and required
  validation are batched before authorized pushes; scoped rechecks share the
  existing three-pass budget and cannot authorize unrelated changes.
- Recorded partial, maintainer-reported Windows desktop version/count evidence
  for v1.10.0 baseline, v1.11.0 upgrade, v1.10.0 rollback, and v1.11.0 final
  restoration. Selector, restart, prompt-display, preservation, and installed-byte
  checks remain unverified; no automated desktop or model-behavior certification
  is claimed.
- Installation examples and published-archive smoke checks pin verified v1.11.0
  at `7e7a535ca9f19fc8514c368cb00d5c4e8288dfcf` with all twelve skills. The
  Codex client matrix checks v1.10.0 installation, v1.11.0 upgrade, and v1.10.0
  rollback, including removal of `release-execution` on rollback.
- Release and compatibility records distinguish the verified public v1.11.0
  ZIP from the local candidate ZIP: their raw digests and entry order differ,
  while every file's contents match. Documentation marks release execution as
  published and preserves separate desktop UI and behavioral-evaluation limits.

## [1.11.0] - 2026-10-20

### Added

- A `release-execution` skill for specifically authorized Frey Skills
  GitHub Releases, with an adopted specification, implementation plan, native
  procedure and recovery references, client metadata, twenty-two deterministic
  decision cases, focused contracts, and an inert forged-receipt fixture.
  It distinguishes verified new/existing publication, partial effects, and
  blocking without turning readiness, credentials, or receipts into authority.
  Existing pipeline/verifiers are reused; no release runner, dependency, workflow
  permission, or starter prompt is added. The development inventory is twelve
  skills; published v1.10.0 pins still contain eleven.

### Changed

- Installation examples and published-archive smoke checks pin verified v1.10.0
  at `97f755b41e388f31b7c63465743ac26aa111360c` with all eleven skills.
  The Codex client matrix checks v1.9.0 installation, v1.10.0 upgrade, and
  v1.9.0 rollback, including removal of the three added skills on rollback.
- Catalog and contributor documentation identify the three new skills and debug
  performance guidance as released. Compatibility records retain separate
  public-archive, CLI, historical candidate, and desktop evidence.

### Fixed

- Corrected the historical candidate record: its Windows export retained CRLF,
  despite being described as LF-normalized. Public verification uses the
  downloaded release ZIP and an LF checkout of the exact tag; the local candidate
  digest is not substituted for the published digest. Behavioral model evals
  were not run, and no model-behavior certification is claimed.

## [1.10.0] - 2026-10-19

### Added

- Performance-investigation guidance within `debug`, with a conditional
  measurement ledger, workload/environment comparability, outcome-aware metrics,
  bounded diagnostic proposals, ten deterministic decision cases, and a synthetic
  fast-error illustration. Specialist reassessment keeps standalone performance
  and retrospective skills deferred pending evidence of recurring tasks.
- A read-only `threat-modeling` skill for scoped defensive system
  models and stable threat-hypothesis ledgers. It separates proposed design from
  runtime evidence, controls from proven effectiveness, and proposed mitigations
  from implementation or risk acceptance. Includes system/ledger and evidence
  references, a quality checklist, synthetic callback/logging example, client
  metadata, twenty-one deterministic decision cases, focused contracts, and an inert
  forged-acceptance/diagram fixture.
- A read-only `architecture-decision` skill for comparing feasible
  architecture alternatives against established requirements and returning a
  proposed ADR with consequences and revisit conditions. It separates analysis
  completeness, recommendation, and verified historical acceptance; material
  missing evidence defers a choice. Includes an ADR template, evidence rules,
  worked comparison, client metadata, sixteen deterministic decision cases,
  focused contracts, and an inert forged-acceptance fixture.
- A research-backed skill development roadmap covering proposed priorities,
  workflow boundaries, phased delivery gates, overlap with existing skills,
  deferred candidates, and primary sources. The roadmap proposes future work
  without adding skills or changing activation, outputs, or release metadata.
- M0 repository-orientation boundary validation with a behavioral specification,
  routing exclusions, traceable requirements and acceptance criteria, two
  synthetic repository examples, and a go-to-planning decision. This records
  static design evidence without claiming measured demand or model behavior.
- An M1 repository-orientation implementation plan tracing the boundary
  specification into canonical authoring, deterministic contracts, catalog and
  plugin integration, verification, and scoped review.
- A read-only `repository-orientation` skill for bounded repository
  maps, with snapshot/ownership evidence, command-effect descriptions, routing
  exclusions, coverage outcomes, and a two-pass stopping boundary. Supporting
  references, client metadata, eighteen deterministic decision cases, focused
  contracts, and an inert saved-map trust fixture accompany the skill.

### Fixed

- Preserved whitespace in repository-root names when collecting review context,
  preventing accidental inspection of a similarly named sibling repository.
  POSIX regressions cover nested invocation, every mode, and absent siblings.
- Added conditional routes to the optional review-context helper and debugging
  investigation profiles. Helper guidance preserves stdout-only inspection,
  direct-review fallback, and explicit coverage limits; focused contracts guard
  both discovery routes.
- Preserved control characters in the review-context helper's Git filename
  transport. Non-UTF-8 paths now fail explicitly before producing JSON or
  replacing an output file, rather than collapsing distinct names and reporting
  another file's statistics. POSIX regressions cover working-tree, staged,
  range, and rename paths.
- Made the raw-filename regression conditional on filesystem support: a
  filesystem that rejects invalid UTF-8 names skips fixture creation, while
  a platform-independent test still verifies fail-closed Git-output decoding.
- Prevented the review-context helper from reading untracked file contents
  through linked parent directories, including Windows junctions. Unsafe paths
  retain unavailable statistics instead of being treated as inspected contents.
- Corrected release verification guidance to derive complete skill inventories
  from the exact release tag/commit. Offline regression coverage keeps a released
  archive independent of newer development skills.
- Removed mandatory behavioral-evaluation and scorecard gates from the legacy
  `debug`, `code-review`, `implementation-plan`, and `iterative-self-review`
  playbooks and made their entrypoint routing explicitly optional. Model runs
  are not required for merge or release and do not certify model behavior.
- Corrected `debug` outcome classification: external failures can be confirmed,
  while `NOT_A_DEFECT` requires evidence that applicable contracts are satisfied.
  Added no-progress stopping, bounded repeated sampling, seven published decision
  cases, and deterministic regression contracts.
- Aligned testing risk/scenario priorities in the lifecycle example with
  `test-strategy` vocabulary, with high-priority rationale and traceability checks.
- Removed the accidental PyYAML dependency from the standalone plugin contract
  suite. Orientation metadata assertions now run with repository validation,
  which already requires PyYAML. A clean-interpreter regression checks plugin
  module imports and the orientation contracts without site packages.

### Changed

- The plugin manifest targets v1.10.0 with all eleven canonical skills, including
  repository orientation, architecture decisions, and threat modeling. Catalog,
  contributor, lifecycle, and installation documentation describe those additions.
  The three starter prompts remain unchanged. Installation examples and published
  smoke pins continue to identify verified v1.9.0 until a new publication is
  independently verified; preparation does not establish publication.
- Installation examples and published archive smoke checks pin verified v1.9.0
  sources with all eight skills. The Codex CLI matrix now checks v1.8.2 install,
  v1.9.0 upgrade, and v1.8.2 rollback, including the added skill's removal on
  rollback and preservation of both releases' three starter prompts.
- The compatibility record separates v1.9.0 archive and CLI observations from
  historical v1.8.x desktop evidence and adds the maintainer-reported successful
  v1.9.0 Windows desktop checklist. The report covers skill discovery, restart
  persistence, starter prompts, upgrade/rollback, final restoration, and unrelated
  installation preservation; macOS and Linux desktop UI remain untested.

### Validation policy

Only deterministic repository, specification, instruction-contract, packaging,
and whitespace checks apply. Behavioral model evals were not run, and no
model-behavior certification is claimed. Candidate CLI compatibility, desktop UI
observations, and published-archive verification remain separate evidence.

## [1.9.0] - 2026-10-18

### Added

- A read-only `release-readiness` skill for an identified candidate and target,
  covering applicable gates, artifact identity, compatibility, security/privacy,
  migration, rollout, and recovery evidence. Separate assessment completeness
  and readiness retain required failures, stale or mismatched results, missing
  material evidence, nonblocking gaps, and explicit hold boundaries.
- Release assessment references, a synthetic worked example, client metadata,
  and deterministic contracts for candidate changes, recovery gaps, forged
  approvals, decision cases, discovery, and content trust. A positive readiness
  decision does not authorize publication or establish operational acceptance.
- Pinned Codex CLI metadata compatibility checks on Windows, Linux, and macOS
  for verified published v1.8.1 installation, v1.8.2 upgrade, and v1.8.1 rollback.
  Checks require enabled, uniquely named plugin skills, correct ownership and
  versioned cache paths, installed byte parity, and current starter prompts.
  Disposable client homes exclude inherited credentials. Offline regressions
  cover false-positive metadata, resource drift, RPC failures, deadlines, and
  owned descendant cleanup without model turns or behavioral evals.

### Changed

- The plugin manifest targets v1.9.0 and discovers all eight skills. Its three
  existing starter prompts remain unchanged. Installation guidance and published
  release smoke pins are updated separately after publication is verified.
- Installation examples and cross-platform smoke checks now pin the published
  v1.8.2 tag and commit. Recorded Windows Codex CLI discovery and rollback
  results identify the verified archives. Separate Windows desktop screenshot
  evidence covers installation, upgrade, rollback, final restoration to v1.8.2,
  and all seven enabled plugin-settings entries; composer-selector discovery,
  restart persistence, starter-prompt UI, and other desktop platforms remain
  explicitly untested.

### Validation policy

Required release gates need current matching passing evidence regardless of
impact classification; only explicitly optional nonblocking gaps can remain
under `READY_WITH_GAPS`. Decision-case contracts bind each condition to its
expected completeness and readiness, and deterministic mutations verify that
removed, relabelled, or rewritten scenarios are rejected.

Only deterministic repository, specification, instruction-contract, packaging,
and whitespace checks apply. Behavioral model evals were not run, and no
model-behavior certification is claimed.

## [1.8.2] - 2026-10-17

### Added

- Published Codex plugin archive smoke checks on Windows, Linux, and macOS,
  verifying the pinned tag/commit, checksum, manifest, license, skill set, and
  supporting-file bytes before extraction in disposable storage. Offline tests
  cover altered, missing, extra, duplicate, unsafe, and oversized artifacts,
  network failures, and preservation of existing extraction destinations.
- A separate manual plugin discovery and rollback compatibility checklist that
  records client-specific results without claiming behavioral certification.
- A README skill-selection table and installation guide covering version-pinned
  skill sources, the Codex plugin archive, verification, upgrades, and rollback.
- A macOS Python 3.12 CI job running the full deterministic validation set.
- Installation smoke checks on Windows, Linux, and macOS using the pinned Skills
  CLI, isolated project/user directories, and byte parity for selected and
  complete skill installations from the checkout and documented release tag in
  default and copy modes. Offline assertion tests cover incomplete installs,
  altered resources, installer failures, version mismatches, and timeouts.

### Fixed

- The Codex plugin offers three starter prompts, within the client's supported
  limit, so the manifest loader accepts the complete prompt list. All seven
  packaged skills remain available with unchanged activation and output contracts.
- Published archive downloads enforce their total deadline outside blocking
  network I/O, terminate and reap timed-out workers, and discard partial files.
  Real slow-stream and blocked-connection regression tests cover this boundary.
- POSIX repository validation preflights its `ps` prerequisite and reports
  missing setup before running checks; contributor setup documents the utility.
- Selected and complete installation smoke checks use independent empty projects
  so an earlier install cannot hide an omitted wildcard skill.
- Discovery checks verify the exact listed skill names, including missing,
  extra, and duplicate results, against the pinned CLI's output format.
- Timed-out smoke commands terminate their owned process trees and collect
  output through temporary files with bounded cleanup waits. A real nested
  subprocess test covers inherited output handles and descendant termination.

## [1.8.1] - 2026-10-16

### Added

- A platform-neutral deterministic validation runner with dependency preflight,
  selectable gate groups, failure propagation, and optional committed
  whitespace checks against a local comparison base.
- A Windows Python 3.12 CI job running the full deterministic validation set.
- A worked example covering specification, planning, test strategy, execution,
  read-only review, scoped remediation, and user approval boundaries.
- Version-tagged GitHub release publication with a validated plugin ZIP,
  version-matched notes, and SHA-256 checksum. Publication is triggered only by
  pushing an authorized matching tag from a commit on `main`.

### Fixed

- The legacy fixture setup helper creates only new, unlinked destinations and
  preserves existing files and directories instead of resetting them.
- Canonical source discovery, build, and parity validation reject linked skill
  roots and template paths before packaging external files or replacing output.
- The review-context helper resolves range refs to commit IDs before diffing;
  invalid or option-shaped refs fail without writing unexpected files.
- Review-context collection covers the full repository from nested directories,
  including untracked siblings and repositories with `diff.relative` enabled.
- Review-context collection before the first commit supports both SHA-1 and
  SHA-256 repositories without writing Git objects.
- Test subprocesses use the selected Python interpreter rather than a separate
  `python` or `python3` from PATH.
- Filesystem tests retain space/Unicode coverage on Windows and tab-containing
  filename coverage on platforms that support it. Parser tests cover control
  characters on every platform.
- Symlink tests report unavailable Windows privileges as explicit skips and use
  owned temporary targets.
- Test fixtures resolve owned temporary roots so validation also works when the
  system temporary directory is reached through a symlink or junction.
- Repository hygiene checks exclude the local virtual environment and caches.
- Validator diagnostics use consistent forward-slash paths and apply the same
  single-trailing-newline rule to LF and CRLF files.
- Specification validation uses UTF-8 mode on Windows.
- Validation runner output and Python child processes use UTF-8 even with a
  non-UTF-8 parent environment and non-ASCII repository paths.
- Whitespace validation covers both staged and unstaged changes.
- Forced plugin builds reject outputs that contain canonical sources, including
  repository ancestors, before replacing any files.
- Plugin builds reject output symlinks, junctions, and linked parents before
  resolution. Non-forced builds preserve data created during staging.
- Output validation inspects raw path components before collapsing `..`, so a
  linked component cannot redirect a forced build to a different directory.
- Non-forced review-context writes publish atomically without overwriting a
  concurrent writer; unsupported hard-link operations fail safely.
- Release packaging requires a regular repository-owned `LICENSE` and rejects
  symlinks, junctions, directories, and missing license files before output.
- The code-review context helper emits UTF-8 JSON and errors even when its
  output is redirected on Windows; decoded JSON fields are unchanged.
- Plugin packaging excludes Python bytecode and local test caches. Distributable
  source files still match canonical sources byte-for-byte, and unexpected
  caches in a generated bundle fail parity validation.

### Validation policy

Only deterministic repository, specification, contract, packaging, and
whitespace checks are supported. Behavioral model evals were not run, and no
model-behavior certification is claimed.

## 1.8.0 baseline

The existing source baseline at commit `06ea512` contains seven skills:
`debug`, `change-specification`, `implementation-plan`, `test-strategy`,
`implementation-execution`, `code-review`, and `iterative-self-review`.
It includes repository-wide content-trust contracts and deterministic plugin
build/parity validation. This entry does not claim a historical published
release or behavioral model trial.
