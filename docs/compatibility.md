# Recorded plugin compatibility

## v2.1.0 verification

The [release record](release-v2.1.0.md) identifies the verified archive and
tagged sources. The [post-merge CI run](https://github.com/BlizzardBlast/frey-skills/actions/runs/51710999234)
at `b1ed674` passed on Ubuntu, Windows and macOS. The checks pin v2.1.0
and use [v2.0.0](release-v2.0.0.md) as the upgrade and rollback baseline.
Both versions ship ten public skills. The [archive check](../scripts/smoke_release.py)
expects the evaluation files included in v2.0.0 and verifies their absence
in v2.1.0.

| Check | Result | Evidence |
| --- | --- | --- |
| Published ZIP | PASS | `python scripts/smoke_release.py` verified checksum `3f076a8c0e5aaedd854a63c338521f15664d4302ce817cb47976dd48d46b6350` and all 86 packaged files byte for byte against tagged commit `7f4da1f9c09f73bcccfbab8b524867cbacc96483` (excluding `<skill>/evals/`). |
| Skills CLI 1.7.2 | PASS (CI) | Installation and reinstall checks passed for the pinned releases and checkout. |
| Codex CLI 0.150.1 | PASS (CI) | Discovery, upgrade from v2.0.0 to v2.1.0 and rollback to v2.0.0 passed in isolated client homes. |
| Desktop UI | NOT_TESTED | No desktop session was exercised. CLI and static checks do not establish desktop behavior or certify model activation. |

## v2.0.0 verification

The [release record](release-v2.0.0.md) identifies the verified archive and
tagged sources. The installation and archive checks pin v2.0.0. The previous
release for upgrade and rollback is v1.16.0. See the [migration guide](migration-v2.md)
for the two retired public entry points and cleanup precautions.

Local Windows results on 2026-12-13 used Python 3.12.14 and Node.js 24.23.0.

| Check | Result | Evidence |
| --- | --- | --- |
| Published ZIP | PASS | The checksum and all 147 files matched the release record and tagged source. |
| Skills CLI 1.7.2 | PASS | The pinned source and checkout listed ten public skills. Individual planning and review installs and wildcard installs matched source bytes in default and copy modes. The checkout also passed recursive discovery of eleven skills and explicit maintainer installation. |
| Standalone reinstalls | PASS | In project and global scopes, v1.16.0 to v2.0.0 retained both retired folders, including a local edit. Reinstalling the checkout over v2.0.0 also passed. Unrelated skills and the other scope were preserved. |
| Codex CLI 0.150.1 | PASS | Both published and checkout transitions went from twelve enabled skills on v1.16.0 to ten on v2.0.0 and back to twelve on rollback. Ownership, starter prompts and cached bytes matched. A separate fresh checkout install passed. |
| Desktop UI | NOT_TESTED | No desktop session was exercised. CLI checks do not establish desktop behavior or certify model activation. |

## v2 candidate

These earlier Windows observations from 2026-12-13 cover the unpublished
working tree based on `382edb8`.

| Check | Observed result |
| --- | --- |
| Skills CLI 1.7.2, Node.js 24 | Default checkout listing and wildcard install found ten public skills. Individual planning and review installs and explicit maintainer installation matched source bytes in default and copy modes. Recursive discovery found eleven. |
| Standalone project and global reinstalls | Installing the checkout over v1.16.0 left both retired public folders in place, including a local edit. Unrelated skills and the other scope were preserved. |
| Codex CLI 0.150.1 | Fresh v2 install, v1.16.0 to v2 upgrade and rollback passed. The enabled plugin set changed from twelve to ten and back to twelve. Metadata, starter prompts, ownership and cached bytes matched each source. |
| Other clients and platforms | This local check did not cover Linux, macOS or desktop UI behavior. CLI and static checks cannot measure adoption or model routing reliability. |

## Historical coverage

See [v1.16.0 verification](#v1160-verification) for the previous release.
Desktop observations for earlier versions have their own records below.

Historical v1.8.1/v1.8.2 checks were recorded on 2026-10-17 with Windows 11
build 26300 and Codex CLI 0.150.1.
CLI and app-server metadata results are recorded separately from the
[Windows desktop observations](#windows-desktop-observations) below. Desktop
installation, upgrade, rollback, final restoration, and the plugin-settings skill list have
screenshot evidence. For those historical checks, composer-selector discovery
and restart persistence remain **NOT_TESTED**.

## Verified releases

| Release | Tag commit | Plugin ZIP SHA-256 |
| --- | --- | --- |
| [v1.8.1](https://github.com/BlizzardBlast/frey-skills/releases/tag/v1.8.1) | `8fc076daa84782761d3ebf99f8f8902785119796` | `53efeb0114629c2d66ef0b5ca90cdcc6ea1e8e1aee59563b43a54f67864e44c4` |
| [v1.8.2](https://github.com/BlizzardBlast/frey-skills/releases/tag/v1.8.2) | `11720d09c41c63f853f24ff6839eed167db6717e` | `7ee0ef9f99a04c4f5be6a2cad35db8966b77f670161269f8d6994b9ba169e00e` |
| [v1.9.0](https://github.com/BlizzardBlast/frey-skills/releases/tag/v1.9.0) | `9944b36d4406bb89443c5fabdbb15d4d019478fe` | `9e2870289252c26ac96a9bc01303d4b36bd3f96423e311d708e2ade6a889bf65` |
| [v1.10.0](https://github.com/BlizzardBlast/frey-skills/releases/tag/v1.10.0) | `97f755b41e388f31b7c63465743ac26aa111360c` | `616ee291a1bca1ec0719045adf191b9dd773e8c23bed2a73446a865a13687cfc` |
| [v1.11.0](https://github.com/BlizzardBlast/frey-skills/releases/tag/v1.11.0) | `7e7a535ca9f19fc8514c368cb00d5c4e8288dfcf` | `8f6f1d36d213cd8c49094708a4af9e46551212e89135d8fc654e47c6781d8897` |
| [v1.12.0](https://github.com/BlizzardBlast/frey-skills/releases/tag/v1.12.0) | `db98a6aa539c8b00d04faea1a191a0a5feb2be28` | `1563c76f516d558161d4b042ab0b602f3bd1104998f6f8497a20f78bf28d7394` |
| [v1.13.0](https://github.com/BlizzardBlast/frey-skills/releases/tag/v1.13.0) | `b6570ef81cacfb8a4f3f1f3ea0da5764c1417a41` | `f63c78f0fbe4b231c3554bf6f2c3f7af4a9ccff027bb6c4de8ac573b1890a10c` |
| [v1.14.0](https://github.com/BlizzardBlast/frey-skills/releases/tag/v1.14.0) | `45ac0b73ed2fe05f849e919beec78225d84e3266` | `5c614d04428b6a03dd7f608b0d5db935dedebcbf6a8177ae03faedf6c1acb6aa` |
| [v1.15.0](https://github.com/BlizzardBlast/frey-skills/releases/tag/v1.15.0) | `3d0bcb4264b17ae91be755c46c04ef7ba65536bd` | `6af0bc5dc26ccb11e1bda4be3a64373e232087cffdc19bafb7e869e596f4cf63` |
| [v1.16.0](https://github.com/BlizzardBlast/frey-skills/releases/tag/v1.16.0) | `d749f4e7527cd562f70d5b61500e83aa5cd08691` | `76a85a132107665d6c968591efdad22b53eca041ff9d0d14d9f63cbc6468c213` |
| [v2.0.0](https://github.com/BlizzardBlast/frey-skills/releases/tag/v2.0.0) | `8ddede9e925fb726b644183ec1d89d2ad8bde241` | `7f26c58400c4459b8c955fca9a9b7582f5b39dc10a3a52b0942899b54cf0ede7` |
| [v2.1.0](https://github.com/BlizzardBlast/frey-skills/releases/tag/v2.1.0) | `7f4da1f9c09f73bcccfbab8b524867cbacc96483` | `3f076a8c0e5aaedd854a63c338521f15664d4302ce817cb47976dd48d46b6350` |

Each ZIP matches its published `SHA256SUMS` and the tagged manifest, license,
skill set, and supporting-file bytes. The client checks use the downloaded
published archives. The historical v1.10.0 Windows candidate retained CRLF and
had a different digest. The v1.11.0 Windows candidate instead has matching file
contents but different ZIP entry ordering and a different raw digest. Both are
kept separate from the public-archive results below.

## Original manual CLI results

| Check | Result | Observation |
| --- | --- | --- |
| Install v1.8.1 through a local marketplace | PASS | Installed and enabled at version 1.8.1; seven plugin skills discovered once each. |
| Upgrade to v1.8.2 through the same marketplace | PASS | Installed and enabled at version 1.8.2; seven plugin skills resolve to the new version's cache. |
| v1.8.2 starter prompts | PASS | All three prompts survive manifest parsing; the earlier prompt-limit warning is absent. |
| Roll back v1.8.2 to v1.8.1 | PASS | Installed version and all seven plugin skill paths return to 1.8.1. |
| Windows desktop plugin directory and skill selector | NOT_TESTED | Not exercised in the original CLI run; subsequent Windows desktop observations are recorded separately below. |
| macOS and Linux manual client discovery and rollback | NOT_TESTED | No matching local clients were exercised in the original manual check; see automated results below. |

The seven names returned by `skills/list` are `frey-skills:change-specification`,
`frey-skills:code-review`, `frey-skills:debug`,
`frey-skills:implementation-execution`, `frey-skills:implementation-plan`,
`frey-skills:iterative-self-review`, and `frey-skills:test-strategy`.
Assertions use the plugin namespace and version-specific cache paths so
pre-existing standalone user skills cannot satisfy the plugin check.

## Method and limits

Use a disposable consuming project and a separate child-process `CODEX_HOME`
for config and cache. Preserve both extracted releases. Configure its local
marketplace using the [installation guide](installation.md#install-the-codex-plugin-zip).
Record `codex --version`, then use these metadata-only commands:

```text
codex plugin marketplace add <disposable-project> --json
codex plugin add frey-skills@frey-local --json
codex plugin list --marketplace frey-local --json
```

Start a fresh `codex app-server` process for each version. Send `initialize`
with `experimentalApi: true`, acknowledge with `initialized`, then inspect
`skills/list` with the disposable project's `cwds` and `forceReload: true`.
Use `plugin/read` with the local `marketplacePath` to inspect the parsed version
and starter prompts. Change only the marketplace entry's `source.path`, repeat
installation, and start another process for upgrade and rollback.

The child clients have no copied authentication credentials. The app-server's
featured remote catalog warmup emitted an authentication or network warning;
the local plugin install, metadata requests, and skill discovery succeeded.
Existing standalone user skills can still be read by the client; the checks
isolate plugin config/cache and do not change those user skills.

No thread, model turn, skill invocation, or behavioral model eval was run.
These observations do not certify model behavior. Cross-platform CI installation
and archive smoke checks remain separate file-integrity evidence; repeat the
[manual desktop check](installation.md#manual-plugin-compatibility-check) for
the client surface you use.

## Automated CLI compatibility

The initial `scripts/smoke_codex.py` checks used the v1.8.1/v1.8.2 pair below
and pinned Codex CLI 0.150.1. See [v2.0.0 verification](#v200-verification) for current pins.
Those checks verified each archive before installation and compared installed
bytes, enabled skill ownership, unique names, versioned cache paths, and v1.8.2
starter prompts. Every phase used a fresh metadata-only app-server in the same
disposable client home. Inherited credentials and Codex settings were excluded;
the unrelated user-skill fixture survived, and the owned server tree was stopped.

| Surface | Result | Evidence |
| --- | --- | --- |
| Windows CLI 0.150.1 | PASS | Local automated install, upgrade, and rollback on 2026-10-17; both published ZIP digests above matched and all seven installed skills retained byte parity. |
| Linux CLI 0.150.1 | PASS | [Hosted Ubuntu check](https://github.com/BlizzardBlast/frey-skills/actions/runs/39034359545/job/117401091810) on 2026-10-17; install, upgrade, rollback, and all seven skills passed. |
| macOS CLI 0.150.1 | PASS | [Hosted macOS check](https://github.com/BlizzardBlast/frey-skills/actions/runs/39034359545/job/117401091797) on 2026-10-17; install, upgrade, rollback, and all seven skills passed. |
| Windows desktop (manual) | PARTIAL | User-supplied screenshots establish installation, upgrade, rollback, final restoration, and seven enabled plugin-settings entries; see the separate observations below for remaining limits. |

See [Contributing](../CONTRIBUTING.md#codex-client-compatibility-smoke-check) for
the exact command and isolation/deadline details. CLI evidence does not establish
desktop UI compatibility or certify model activation or behavior.

## Windows desktop observations

Recorded on 2026-10-17 on Windows 11 build 26300. Local package metadata
identified the installed `OpenAI.Codex` package as `26.1013.4894.0`; the app's
own About version was not captured. The maintainer supplied nine screenshots
across installation at v1.8.1, upgrade to v1.8.2, rollback to v1.8.1, and final
restoration to v1.8.2 using the same disposable local marketplace. Both published
archives were reverified against the release identities and digests above before
the check.

| Desktop check | Result | Observed evidence |
| --- | --- | --- |
| Local marketplace and plugin entry | PASS | The directory shows Frey Desktop Check and Frey Skills; later installed-plugin settings show an Uninstall control and the matching marketplace identity. |
| Install v1.8.1 | PASS | Plugin About shows version 1.8.1 and the prepared v1.8.1 source directory. |
| Upgrade to v1.8.2 | PASS | Plugin About changes to version 1.8.2 and the prepared v1.8.2 source directory under the same marketplace. |
| Roll back to v1.8.1 | PASS | Plugin About returns to version 1.8.1 and the previous source directory. |
| Plugin-settings skill list | PASS | All seven packaged skills appear once each with enabled toggles in every phase, including Iterative Self-Review. |
| Composer skill selector | NOT_TESTED | The supplied screenshots show plugin settings rather than the composer selector. |
| Discovery persists after a full app restart | NOT_TESTED | The screenshots do not establish a completed quit/reopen sequence, and the maintainer has not separately confirmed it. |
| Desktop starter-prompt display | NOT_TESTED | No starter-prompt UI was captured; CLI manifest-parsing evidence remains separate. |
| Final return to v1.8.2 after rollback | PASS | Plugin About again shows version 1.8.2 and the prepared v1.8.2 source directory under the same marketplace; all seven plugin-settings entries are enabled. |
| Unrelated plugin and standalone-skill preservation | NOT_TESTED | No complete desktop before/after inventory was supplied. |

These results summarize user-observed UI state rather than automated desktop
actions or desktop installed-byte parity. Raw screenshots, temporary filenames,
personal source paths, and unrelated UI details are omitted from this record.
macOS and Linux desktop surfaces remain **NOT_TESTED**. No skill invocation or
behavioral model eval was used to establish these observations, and no
model-behavior certification is claimed.

## v1.9.0 verification

Checked on 2026-10-18 on Windows with Codex CLI 0.150.1 and Skills CLI 1.7.2.
The [release workflow](https://github.com/BlizzardBlast/frey-skills/actions/runs/39085573043)
passed both Windows validation and Linux validation/publication for the tag
commit above. The downloaded public archive, rather than a locally prepared
Windows ZIP, supplies the digest and bytes for the results below.

| Check | Result | Observed evidence |
| --- | --- | --- |
| Published v1.9.0 archive | PASS | `smoke_release.py` verified the tag/commit, SHA256SUMS, manifest, LICENSE, all eight skills, and supporting-file byte parity against an LF checkout of the tag. |
| Skills CLI installations | PASS | `smoke_install.py` verified selected and complete eight-skill installations from both the checkout and v1.9.0 source pin, in default and copy modes, with exact listings and byte parity. |
| Install v1.8.2 | PASS | Seven uniquely named, enabled plugin skills resolve to the isolated 1.8.2 cache. |
| Upgrade to v1.9.0 | PASS | Eight uniquely named, enabled plugin skills resolve to the isolated 1.9.0 cache, including `frey-skills:release-readiness`. |
| Roll back to v1.8.2 | PASS | Exactly seven plugin skills resolve to 1.8.2; the eighth skill is absent. |
| Starter prompts and preservation | PASS | Both versions retain their three prompts, installed files match their verified public archives, and the unrelated standalone skill fixture survives every phase. |
| v1.9.0 Windows desktop UI | PASS (maintainer-reported) | On 2026-10-18 the maintainer confirmed completing the proposed Windows desktop checklist successfully; see the report below. Historical v1.8.x screenshots remain separate evidence. |

The archive and CLI rows record local Windows results. The installation/archive
and Codex client CI matrices are configured to repeat the same pinned checks on Windows,
Linux, and macOS; inspect the matching commit's jobs in the
[CI workflow history](https://github.com/BlizzardBlast/frey-skills/actions/workflows/ci.yml)
for hosted evidence. The metadata checks use disposable credential-free homes
and fresh app-server processes. Those checks ran no model turn, skill invocation,
or behavioral model eval, and no model-behavior certification is claimed.

### Maintainer-reported Windows desktop check

On 2026-10-18 the maintainer responded to the proposed three-step Windows
desktop checklist: "I have done it myself. It works."

The confirmed checklist covered:

1. Upgrade from v1.8.2 to v1.9.0 and confirm all eight skills appear in plugin
   settings and the composer selector.
2. Fully restart the app, confirm skill discovery persists, and confirm the three
   starter prompts appear.
3. Roll back to v1.8.2 and verify seven skills, restore v1.9.0, and confirm
   unrelated installations remain intact.

This is a maintainer-reported pass for that Windows checklist. No new
screenshots, desktop app build, or per-step captures accompanied the report;
do not infer the app build from the historical v1.8.x observations. This report
does not establish desktop installed-byte parity or model behavior. macOS and
Linux desktop UI remain **NOT_TESTED**. Behavioral model evals were not run,
and no model-behavior certification is claimed.

## v1.10.0 verification

Checked on 2026-10-19 on Windows 11 build 26300 with Codex CLI 0.150.1 and
Skills CLI 1.7.2. The [release workflow](https://github.com/BlizzardBlast/frey-skills/actions/runs/39248673037)
passed Windows validation and Linux validation/publication at the tag commit
above. These results use the downloaded public archives. The earlier Windows
candidate retained CRLF and a different digest; it is historical candidate
evidence, not the public artifact used below.

| Check | Result | Observed evidence |
| --- | --- | --- |
| Public v1.10.0 archive | PASS | `scripts/smoke_release.py` verified the tag/commit, public checksum, manifest, license, all eleven skills, and every supporting byte in all 122 files against an LF tagged checkout. |
| Skills CLI installations | PASS | `scripts/smoke_install.py --cli dist/smoke-tools/node_modules/skills/bin/cli.mjs` verified selected and complete eleven-skill installations from both checkout and the v1.10.0 source pin, in default and copy modes, with exact listings, 120 skill-resource files, byte parity, and user-file preservation. |
| Install v1.9.0 | PASS | `scripts/smoke_codex.py --cli dist/codex-smoke-cli/node_modules/@openai/codex/bin/codex.js` discovered exactly eight enabled plugin skills in the isolated 1.9.0 cache. |
| Upgrade to v1.10.0 | PASS | Exactly eleven enabled plugin skills resolve to 1.10.0, including `repository-orientation`, `architecture-decision`, and `threat-modeling`. |
| Roll back to v1.9.0 | PASS | Exactly eight plugin skills resolve to 1.9.0; the three additions are absent. |
| Starter prompts, ownership, and preservation | PASS | Each phase retained three starter prompts, correct plugin ownership and versioned paths, installed public-archive byte parity, and the unrelated standalone skill fixture. |
| v1.10.0 desktop UI at the 2026-10-19 check | NOT_TESTED | No matching desktop observation was available at that check. Later bounded Windows version/count reports from 2026-10-20 are recorded in the [v1.11.0 transition](#maintainer-reported-windows-desktop-transition); they do not establish full UI compatibility. |

Commands used the repository's Python environment and disposable child homes;
the three metadata RPCs ran no model turn or skill invocation. No real agent
installation was modified. Behavioral model evals were not run, and no
model-behavior certification is claimed.

These archive and CLI rows are historical local Windows observations. At that
pin update, the installation, archive, and Codex client matrices were configured
for those published pins on Windows, Linux, and macOS; inspect that exact
pin-update commit's jobs for hosted evidence.
See the [release record](release-v1.10.0.md) for public and historical candidate
identities, and keep the [optional desktop checklist](installation.md#manual-plugin-compatibility-check)
separate from those automated checks.

## v1.11.0 verification

Checked on 2026-10-20 on Windows with Python 3.12.14, Codex CLI 0.150.1,
and Skills CLI 1.7.2. The
[release workflow](https://github.com/BlizzardBlast/frey-skills/actions/runs/39348469828)
passed Windows validation and Linux validation/publication for
`7e7a535ca9f19fc8514c368cb00d5c4e8288dfcf`. Archive and Codex transition
results below use the downloaded public ZIPs. The Skills CLI row distinguishes
checkout installations from the identified published source pin.

| Check | Result | Observed evidence |
| --- | --- | --- |
| Public v1.11.0 archive | PASS | `scripts/smoke_release.py` verified the annotated release's exact commit, public checksum, manifest, license, all twelve skills, and all 126 archive files against an LF tagged checkout. ZIP SHA-256 is `8f6f1d36d213cd8c49094708a4af9e46551212e89135d8fc654e47c6781d8897`. |
| Skills CLI installations | PASS | `scripts/smoke_install.py --cli dist/smoke-tools/node_modules/skills/bin/cli.mjs` checked checkout and v1.11.0 source-pin installations: selected/complete skill sets, default/copy modes, exact listings, 124 skill-resource files, byte parity, and user-file preservation. |
| Install v1.10.0 | PASS | `scripts/smoke_codex.py --cli dist/codex-smoke-cli/node_modules/@openai/codex/bin/codex.js` discovered exactly eleven enabled plugin skills in the isolated 1.10.0 cache. Its public archive was independently verified against the commit/digest in the release table above. |
| Upgrade to v1.11.0 | PASS | Exactly twelve enabled plugin skills resolve to 1.11.0, including `frey-skills:release-execution`; installed bytes match the public archive. |
| Roll back to v1.10.0 | PASS | Exactly eleven plugin skills resolve to 1.10.0; `release-execution` is absent. |
| Starter prompts, ownership, and preservation | PASS | Each phase retained its three starter prompts, correct plugin ownership and versioned cache paths, installed public-archive byte parity, and the unrelated standalone skill fixture. |
| v1.11.0 Windows desktop UI | PARTIAL (maintainer-reported) | The maintainer reported baseline version 1.10.0, upgrade to 1.11.0 with twelve skills, rollback to 1.10.0 with eleven skills, and final restoration to 1.11.0 with twelve skills; see the bounded observations below. |

The commands used the repository's Python environment and disposable,
credential-free child homes. Downloaded helpers were not executed. Metadata
RPCs started no model turn or skill invocation; behavioral model evals were not
run, and no model-behavior certification is claimed.

These rows are historical local Windows observations. At the v1.11.0 pin
update, the installation/archive and Codex client CI matrices targeted that
source/archive and the published v1.10.0/v1.11.0 transition on Windows, Linux,
and macOS. Inspect that exact pin-update commit's jobs for hosted evidence
rather than extending the local result to another platform. See the
[release record](release-v1.11.0.md) for independent public and candidate ZIP
identities. The [desktop checklist](installation.md#manual-plugin-compatibility-check)
remains optional and separate.

### Maintainer-reported Windows desktop transition

Recorded on 2026-10-20 (Asia/Jakarta) using the same existing disposable local
marketplace for every phase. Both public release archives and their copied
files were verified against the pinned commits and digests above before the
catalog was switched. Isolated CLI metadata checks separately resolved the
expected eleven/twelve skills and three starter prompts; those checks do not
establish desktop UI behavior.

| Desktop phase | Result | Maintainer-reported observation |
| --- | --- | --- |
| Baseline | PASS for version only | Plugin version 1.10.0; the baseline skill count was not reported. |
| Upgrade | PASS for version/count | Plugin version 1.11.0 with twelve skills. |
| Rollback | PASS for version/count | Plugin version 1.10.0 with eleven skills. |
| Final restoration | PASS for version/count | Plugin version 1.11.0 with twelve skills. The local catalog remains on v1.11.0. |

These are maintainer-reported observations, not automated desktop actions or
screenshots. The specific discovery surface, unique/enabled entries, individual
`release-execution` entry or its absence on rollback, composer-selector
discovery, restart persistence, starter-prompt display, preservation of unrelated
plugins/standalone skills, and desktop installed-byte parity were not established;
those checks remain **NOT_TESTED**. Windows package metadata identified
`OpenAI.Codex` version `26.1013.4894.0` on Windows build 26300; the app's displayed
About version was not reported. macOS and Linux desktop UI remain **NOT_TESTED**.
Behavioral model evals were not run, and no model-behavior certification is claimed.

## v1.12.0 verification

The [release workflow](https://github.com/BlizzardBlast/frey-skills/actions/runs/40150936254)
passed its Windows validation and Linux validation/publication jobs on
2026-10-25 for annotated tag `v1.12.0` at
`db98a6aa539c8b00d04faea1a191a0a5feb2be28`. The public ZIP and release notes
were independently compared with the exact tagged sources.

The following local Windows checks ran on 2026-10-25 with Python 3.12.14,
Node.js 24.22.0, Skills CLI 1.7.2, and Codex CLI 0.150.1.

| Check | Result | Observed evidence |
| --- | --- | --- |
| Public v1.12.0 archive | PASS | The downloaded ZIP matches its public checksum, manifest, license, all twelve skills, and every byte in all 133 archived files against an LF tagged checkout. Its digest is recorded in the release table above. |
| Skills CLI installations | PASS | `scripts/smoke_install.py --cli dist/smoke-tools/node_modules/skills/bin/cli.mjs` verified checkout and pinned v1.12.0 source installations: selected/complete skill sets, default/copy modes, exact listings, all 131 skill-resource files, byte parity, and user-file preservation. |
| Codex CLI published transition | PASS | `scripts/smoke_codex.py --cli dist/codex-smoke-cli/node_modules/@openai/codex/bin/codex.js` verified v1.11.0 install, v1.12.0 upgrade, and v1.11.0 rollback; every phase discovered twelve enabled skills and passed version-specific cache and public-archive byte comparisons. |
| Codex CLI checkout transition | PASS | The same command separately verified v1.11.0 install, checkout v1.12.0 upgrade, and v1.11.0 rollback in a different home/cache. Every phase passed exact names, ownership, starter prompts, installed bytes, and unrelated user-skill preservation. |
| v1.12.0 desktop UI | PARTIAL (maintainer-reported) | On 2026-10-25 the maintainer reported a successful desktop trial; see the bounded report below. Individual checklist results were not supplied. |

Both published releases contain twelve skills. Version-specific cache paths and
exact installed supporting-file bytes distinguish an upgrade and rollback even
when the skill counts are equal. The v1.12.0 skill-resource set has 131 files;
the v1.11.0 set has 124.

CLI checks used disposable homes without inherited credentials or real Codex
configuration. Downloaded helpers were not executed. The app-server handled
metadata requests only; no skill invocation or model turn was started.

The existing CI matrices target these source/archive and transition pins on
Windows, Linux, and macOS. Inspect the exact pin-update commit's jobs for hosted
evidence. Local archive and CLI results do not establish desktop acceptance,
skill activation, or model behavior. Behavioral model evals were not run and no
model-behavior certification is claimed.

### Maintainer-reported v1.12.0 desktop trial

On 2026-10-25, after the optional v1.12.0 desktop compatibility check was
proposed, the maintainer reported: "It works. I have tried it." Record this as
successful use reported by the maintainer, separate from automated verification.

The report did not supply the app build, installed version or bytes, skill
count, or individual checklist outcomes. Exact inventory and uniqueness in
plugin settings and the composer selector, restart persistence, upgrade and
rollback, starter-prompt display, and unrelated-installation preservation
remain **NOT_TESTED** for v1.12.0 desktop UI. No additional desktop automation
or behavioral model eval was run; this report does not certify model behavior.

## v1.16.0 verification

The [release workflow](https://github.com/BlizzardBlast/frey-skills/actions/runs/47346733314)
passed Windows and Linux validation and published v1.16.0. The downloaded ZIP
matched its checksum and all 150 files matched the exact tagged source.
See the [release record](release-v1.16.0.md).

Local Windows checks on 2026-12-04 used Python 3.12.14 and Node.js 24.23.0.

| Check | Result | Evidence |
| --- | --- | --- |
| Skills CLI 1.7.2 | PASS | The checkout and v1.16.0 source passed selected and complete skill installations in default and copy modes with file-byte parity. |
| Codex CLI 0.150.1 | PASS | The published archive and checkout candidate each passed v1.15.0 installation, v1.16.0 upgrade, and v1.15.0 rollback with twelve enabled skills and cache byte parity. |
| v1.16.0 desktop UI | NOT_TESTED | No desktop session was exercised for this release. |

At that check, the shared source and archive pin was v1.16.0 at
`d749f4e7527cd562f70d5b61500e83aa5cd08691`. The Codex upgrade and rollback
baseline was v1.15.0 at `3d0bcb4264b17ae91be755c46c04ef7ba65536bd`.

## v1.15.0 verification

The [release workflow](https://github.com/BlizzardBlast/frey-skills/actions/runs/43423366888)
passed for annotated tag `v1.15.0` at `3d0bcb4264b17ae91be755c46c04ef7ba65536bd`.
The public archive and checksum were independently verified against that exact
source; see the [release record](release-v1.15.0.md).

Local Windows checks on 2026-11-13 used Python 3.12.14, Node.js 24.22.0,
Skills CLI 1.7.2, and Codex CLI 0.150.1 with disposable projects and homes.

| Check | Result | Evidence |
| --- | --- | --- |
| Public archive | PASS | The downloaded checksum and all 150 archive entries matched the exact tagged source. |
| Skills CLI installations | PASS | `scripts/smoke_install.py` checked checkout and pinned v1.15.0 sources, selected and complete sets, default and copy modes, and file-byte parity. |
| Codex CLI transitions | PASS | `scripts/smoke_codex.py` checked v1.14.0 installation, v1.15.0 upgrade, and v1.14.0 rollback separately for the published archive and checkout candidate. Each phase had twelve enabled skills and installed-byte parity. |
| v1.15.0 desktop UI | PARTIAL (maintainer-reported) | On 2026-11-20 the maintainer reported the [manual plugin compatibility check](installation.md#manual-plugin-compatibility-check) as passing; individual checklist outcomes were not supplied. See the bounded report below. |

At that check, the shared source/archive pin was v1.15.0 and the Codex baseline
was v1.14.0 at `45ac0b73ed2fe05f849e919beec78225d84e3266`. Archive verification
does not establish desktop acceptance or certify model behavior. The maintainer report
below is separate evidence. Hosted CI for this pin update must be evaluated on
its own revision.

### Maintainer-reported v1.15.0 desktop check

On 2026-11-20 the maintainer reported: "The manual plugin compatibility check
passes for the 1.15.0." Record this as a successful general desktop check
reported by the maintainer, not as automated observation or a per-criterion
result.

The report did not provide separate results for the desktop app build, exact
skill counts or uniqueness, selector and starter-prompt display, restart
persistence, v1.14.0 rollback, unrelated-installation preservation, or
installed-cache byte parity. Those individual outcomes remain **NOT_TESTED** as
separately evidenced criteria; this does not assert that the maintainer omitted
them from the check. The local environment inspected after the report was
Windows 11 build 26300 with packaged `OpenAI.Codex 26.1111.9664.0` and primary
runtimes through `26.1119.907.0`; the report did not independently confirm the
client version or the installation route. No desktop automation or behavioral
model evaluation was run by the assistant.

## v1.14.0 verification

The [release workflow](https://github.com/BlizzardBlast/frey-skills/actions/runs/40679022979)
passed for annotated tag `v1.14.0` at `45ac0b73ed2fe05f849e919beec78225d84e3266`.
The public archive and checksum were independently verified against that exact
source; see the [release record](release-v1.14.0.md).

Local Windows checks on 2026-10-28 used Python 3.12.14, Node.js 24.22.0,
Skills CLI 1.7.2, and Codex CLI 0.150.1 with disposable projects and homes.

| Check | Result | Evidence |
| --- | --- | --- |
| Public archive | PASS | `scripts/smoke_release.py` checked the checksum, license, manifest, twelve skills, and all 145 archive files against the exact tagged source. |
| Skills CLI installations | PASS | `scripts/smoke_install.py` checked checkout and pinned v1.14.0 sources with selected and complete sets, default and copy modes, and file-byte parity. |
| Codex CLI transitions | PASS | `scripts/smoke_codex.py` checked v1.13.0 installation, v1.14.0 upgrade, and v1.13.0 rollback, separately for the published archive and checkout candidate. Each phase had twelve enabled skills and installed-byte parity. |
| v1.14.0 desktop UI | PARTIAL (maintainer-reported) | On 2026-10-29 the maintainer reported completing the desktop check thoroughly and said repeated changes from v1.13.0 to v1.14.0 worked; individual checklist outcomes were not supplied. |

At that check, the shared source/archive pin was v1.14.0; the Codex baseline was v1.13.0 at
`b6570ef81cacfb8a4f3f1f3ea0da5764c1417a41`. The automated checks above do not
independently establish desktop acceptance or certify model behavior. Hosted CI
for this pin update must be evaluated on its own revision.

### Maintainer-reported v1.13.0 to v1.14.0 desktop check

On 2026-10-29, after a local marketplace check was prepared, the maintainer
reported: "The desktop check is done thoroughly. Even after repeatedly changing
from v1.13.0 to v1.14.0, it works." Record this as a successful general desktop
check and repeated v1.13.0-to-v1.14.0 changes reported by the maintainer, not as
automated observation.

The report did not provide separate results for exact skill counts or
uniqueness, selector and starter-prompt display, restart persistence, rollback,
unrelated-installation preservation, or installed-cache byte parity. Those
individual outcomes remain **NOT_TESTED** as separately evidenced criteria; this
does not assert that the maintainer omitted them from the check. The test project
was prepared on Windows 11 build 26300 with package `OpenAI.Codex 26.1023.6621.0`;
the report did not independently confirm the client version or test environment.
No behavioral model evaluation or desktop automation was run by the assistant.

## v1.13.0 verification

The [release workflow](https://github.com/BlizzardBlast/frey-skills/actions/runs/40204476512)
passed Windows validation and Linux validation/publication on 2026-10-25 for
annotated tag `v1.13.0` at `b6570ef81cacfb8a4f3f1f3ea0da5764c1417a41`.
The public archive and release notes were independently compared with the exact
tagged sources; see the [release record](release-v1.13.0.md#verified-publication).

Fresh local Windows checks ran on 2026-10-26 with Python 3.12.14, Node.js
24.22.0, Skills CLI 1.7.2, and Codex CLI 0.150.1. Commands used the repository's
existing native smoke runners and already installed pinned CLI packages.

| Check | Result | Observed evidence |
| --- | --- | --- |
| Public v1.13.0 archive | PASS | `scripts/smoke_release.py` verified the public checksum, manifest, license, all twelve skills, and every byte of all 134 archived files against an LF checkout of the exact tagged commit. The digest matches the release table above. |
| Skills CLI installations | PASS | `scripts/smoke_install.py --cli dist/smoke-tools/node_modules/skills/bin/cli.mjs` checked checkout and pinned v1.13.0 source installations: selected/complete sets, default/copy modes, exact listings, all 132 skill-resource files, byte parity, and disposable user-file preservation. |
| Codex CLI published transition | PASS | `scripts/smoke_codex.py --cli dist/codex-smoke-cli/node_modules/@openai/codex/bin/codex.js` verified v1.12.0 install, v1.13.0 upgrade, and v1.12.0 rollback, with twelve enabled skills in each phase and exact installed public-archive bytes. |
| Codex CLI checkout transition | PASS | The same command separately verified v1.12.0 install, checkout v1.13.0 upgrade, and v1.12.0 rollback in another project/home/cache. All phases passed unique names, plugin ownership, version-specific cache paths, starter prompts, installed bytes, and unrelated user-skill preservation. |
| v1.13.0 desktop UI | PARTIAL (maintainer-reported) | On 2026-10-26 the maintainer reported successful desktop use of both v1.12.0 and v1.13.0; see the bounded report below. Individual checklist outcomes were not supplied. |

At that check, the shared source/archive pin was v1.13.0 at the exact commit
above. The Codex baseline was v1.12.0 at `db98a6aa539c8b00d04faea1a191a0a5feb2be28`.
Both releases contain twelve skills; their skill-resource sets contain 132 and
131 files respectively. Exact bytes and version-specific cache paths distinguish
the upgrade and rollback even when skill counts match.

Logs are retained under ignored `dist/v1.13.0-pins-archive.log`,
`dist/v1.13.0-pins-skills.log`, and `dist/v1.13.0-pins-codex.log`. The existing
CI matrices exercised those pins on Windows, Linux, and macOS; local results
above do not substitute for the exact pin-update head's hosted jobs.

All CLI checks used disposable state without inherited credentials or real
Codex configuration. Downloaded helpers were data only. No thread, model turn,
skill invocation, or behavioral model eval was run. These results do not certify
model behavior, desktop compatibility, or marketplace acceptance.

### Maintainer-reported v1.12.0 and v1.13.0 desktop trials

On 2026-10-26, after the optional desktop compatibility check was prepared, the
maintainer reported: "I have tried this and it already works." Asked whether
this referred to v1.13.0, the v1.12.0 baseline, or both, the maintainer answered:
"Both versions." Record successful desktop use reported for both releases,
separately from automated archive and isolated CLI verification.

The report identifies both release versions without individual checklist
outcomes or enabled skill counts. Windows package metadata
`OpenAI.Codex 26.1021.3705.0` came from read-only inspection during preparation;
the app's own About version was not captured. The prepared test catalog still
selects v1.12.0; this source selection does not establish the installed version,
the phase order, or where the maintainer performed the trials.

Exact inventory and uniqueness in plugin settings and the composer selector,
restart persistence, upgrade/rollback/final-restoration behavior, starter-prompt
display, unrelated-installation preservation, and installed-byte parity remain
**NOT_TESTED** in the desktop checklist. This denotes missing criterion-level
evidence, not a claim that the maintainer did not perform those checks. No
desktop automation or behavioral model eval was run in response to this report,
and no model-behavior certification is claimed.
