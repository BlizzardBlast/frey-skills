# v2.0.0 release record

GitHub published [v2.0.0](https://github.com/BlizzardBlast/frey-skills/releases/tag/v2.0.0)
on 2026-12-13 (Asia/Jakarta). Annotated tag object
`a48960e0b0faf1cb3c4baee0ac73b61ac75e4916` resolves to reviewed commit
`8ddede9e925fb726b644183ec1d89d2ad8bde241` from [PR #86](https://github.com/BlizzardBlast/frey-skills/pull/86).
All thirteen [main checks](https://github.com/BlizzardBlast/frey-skills/actions/runs/49076723863)
and both [release jobs](https://github.com/BlizzardBlast/frey-skills/actions/runs/49076930915)
passed on that commit.

Independent verification downloaded [frey-skills-2.0.0.zip](https://github.com/BlizzardBlast/frey-skills/releases/download/v2.0.0/frey-skills-2.0.0.zip)
and [SHA256SUMS](https://github.com/BlizzardBlast/frey-skills/releases/download/v2.0.0/SHA256SUMS).
The ZIP matched the published checksum and local build. All 147 files matched
the tagged sources byte for byte, including the license, plugin manifest and
145 files across ten public skills.

```text
7f26c58400c4459b8c955fca9a9b7582f5b39dc10a3a52b0942899b54cf0ede7  frey-skills-2.0.0.zip
```

Read the [migration guide](migration-v2.md) before upgrading. It covers saved
test strategy prompts, retained standalone skills, maintainer installation
and rollback. See the [compatibility record](compatibility.md#v200-verification)
for client checks and their limits.
