# Migrating Frey Skills from v1.16.0 to v2

[v2.0.0](release-v2.0.0.md) ships ten public skills. The maintainer skill is
available separately from the tagged source. The [installation guide](installation.md)
covers the public source and plugin ZIP.

## Change saved prompts

| Previous request | v2 request |
| --- | --- |
| `$implementation-plan` | Keep the request for an ordered plan with proportional checks. |
| `$test-strategy` | Ask `$implementation-plan` for a **test strategy only**, with prioritized risks, data, scenarios and test readiness. |
| Separate plan and test strategy | Ask `$implementation-plan` for both. Share the evidence and map each step to its scenarios. |
| `$release-execution` from the public plugin | Maintainers can install the standalone skill below. |
| `$implementation-execution` | Keep the request to execute an approved implementation plan. A test strategy alone is ineligible. |
| Release assessment | Keep `$release-readiness`. It cannot publish. |

Update agent instructions, shortcuts and automation prompts, including qualified
`frey-skills:test-strategy` and `frey-skills:release-execution` names. The old
names have no plugin aliases. Pin v1.16.0 if a client depends on them.
An older strategy can supply coverage evidence. Recheck it against the current
change. Only a separately approved eligible implementation plan permits edits.

## Before upgrading

Record the current source tag or commit, agent, project or global scope, selected
skills, installation method and local modifications. Preserve local changes
outside the installation before replacing anything. Check for duplicate names
across the plugin, project and user folders. Use one route for a given skill.

- **Plugin**. Test in an isolated client first. Verify the manifest, the ten
  enabled plugin-owned names from the [selector](../README.md#choose-a-skill),
  and all three prompts. The testing prompt must invoke `$implementation-plan`.
  The plugin has no maintainer tools. Do not edit its cache.
- **Standalone**. From the intended project, inspect the new source first.
  Use the original agent and scope. Add `--global` only for a user installation,
  and retain `--copy` if used before.

```sh
npx skills@1.7.2 add https://github.com/BlizzardBlast/frey-skills/tree/v2.0.0 --list
npx skills@1.7.2 add https://github.com/BlizzardBlast/frey-skills/tree/v2.0.0 --skill implementation-plan --agent codex
```

Verify the new planning folder includes its testing references and the default
list contains ten skills. Reinstall other selected skills from the same revision.
Check project and global lists separately. In [Windows CLI checks](compatibility.md#v200-verification),
reinstalling all public skills over v1.16.0 left both retired folders in place
in each scope. Other update methods may also rediscover a moved skill.
Remove obsolete copies of `test-strategy` and public `release-execution` only
after verifying source, agent, ownership, scope and saved changes. Use scoped
installer removal with confirmation. Leave ambiguous, shared, unrelated or
modified copies untouched until reconciled. Never remove an entire skills folder.

## Maintainer installation

Use a local checkout of the [v2.0.0 source](https://github.com/BlizzardBlast/frey-skills/tree/v2.0.0)
at `8ddede9e925fb726b644183ec1d89d2ad8bde241`. The plugin ZIP excludes this skill.
Replace `<checkout>` with the absolute path to that source tree.

```sh
npx skills@1.7.2 add "<checkout>/maintainer/release-execution" --agent codex
```

The pinned CLI's normal root scan excludes the nested directory. A recursive
`--full-depth` scan can find all eleven skills in a clean source tree. Check
the listing before a bulk install. This is a distribution choice, not an access
control. Invoke `$release-execution` explicitly. Even invocation grants no
publication authority. Follow the [release procedure](../RELEASING.md).

## Interruption and rollback

If prompts, ownership, references or installed bytes disagree, stop using the
affected installation. Identify the actual version and partial effects before
retrying. Reinstall the recorded previous source through the same route and
scope. For v1.16.0 use the [verified release](release-v1.16.0.md) and its
checksum for the plugin, or the pinned standalone tag for the previous selection.
Restore saved prompts and verify the original skill set, including both former
names for a full v1.16.0 install. Reconcile any separately installed maintainer
copy before enabling the old plugin. Confirm unrelated skills and local changes
survived. Never rewrite a tag or replace published assets to recover a client.
