#!/usr/bin/env python3
"""Validate the generated frey-skills Codex plugin bundle."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Iterable, Optional

try:
    from scripts.build_plugin import BuildError, reject_symlinks, validate_output_path
    from scripts.repository_layout import SourcePathError, discover_skill_names, is_runtime_artifact, validate_source_path
except ModuleNotFoundError:
    from build_plugin import BuildError, reject_symlinks, validate_output_path
    from repository_layout import SourcePathError, discover_skill_names, is_runtime_artifact, validate_source_path


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
PLUGIN_TEMPLATE = REPOSITORY_ROOT / "plugin-template"
EXPECTED_AUTHOR_URL = "https://github.com/BlizzardBlast"
EXPECTED_REPOSITORY_URL = "https://github.com/BlizzardBlast/frey-skills"
DISALLOWED_TOP_LEVEL_FIELDS = {"apps", "mcpServers", "hooks", "marketplace"}
DISALLOWED_INTERFACE_FIELDS = {"brandColor", "composerIcon", "logo", "logoDark", "screenshots"}
ALLOWED_TOP_LEVEL_FIELDS = {
    "name",
    "version",
    "description",
    "author",
    "homepage",
    "repository",
    "license",
    "keywords",
    "skills",
    "interface",
}
ALLOWED_AUTHOR_FIELDS = {"name", "url", "email"}
ALLOWED_INTERFACE_FIELDS = {
    "displayName",
    "shortDescription",
    "longDescription",
    "developerName",
    "category",
    "capabilities",
    "websiteURL",
    "privacyPolicyURL",
    "termsOfServiceURL",
    "defaultPrompt",
}
REQUIRED_INTERFACE_FIELDS = {
    "displayName",
    "shortDescription",
    "longDescription",
    "developerName",
    "category",
    "capabilities",
    "websiteURL",
    "defaultPrompt",
}
REQUIRED_KEYWORDS = {
    "acceptance-criteria",
    "agent-skills",
    "change-specification",
    "codex",
    "code-review",
    "implementation-execution",
    "implementation-plan",
    "iterative-review",
    "planning",
    "requirements",
    "review",
    "risk-based-testing",
    "self-review",
    "test-strategy",
    "testing",
    "writing",
}
SEMVER_PATTERN = re.compile(
    r"^(0|[1-9][0-9]*)\."
    r"(0|[1-9][0-9]*)\."
    r"(0|[1-9][0-9]*)"
    r"(?:-(?:0|[1-9][0-9]*|[0-9]*[A-Za-z-][0-9A-Za-z-]*)(?:\."
    r"(?:0|[1-9][0-9]*|[0-9]*[A-Za-z-][0-9A-Za-z-]*))*)?"
    r"(?:\+[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?$"
)


def parse_args(argv: Optional[list[str]] = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bundle", type=Path, help="Path to the generated plugin bundle root.")
    return parser.parse_args(argv)


def main(argv: Optional[list[str]] = None) -> int:
    args = parse_args(argv)
    bundle = args.bundle.expanduser()
    errors = validate_bundle(bundle)
    if errors:
        print("Plugin bundle validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print(f"Plugin bundle validation passed: {bundle}")
    return 0


def validate_bundle(bundle: Path) -> list[str]:
    errors: list[str] = []
    try:
        bundle = validate_output_path(bundle)
        for name in discover_skill_names(REPOSITORY_ROOT):
            reject_symlinks(REPOSITORY_ROOT / name)
        validate_source_path(PLUGIN_TEMPLATE / ".codex-plugin" / "plugin.json", REPOSITORY_ROOT)
    except (SourcePathError, BuildError, OSError, RuntimeError) as exc:
        return [str(exc)]
    validate_no_symlinks(bundle, errors)
    if errors:
        return errors
    if not bundle.is_dir():
        return [f"bundle path is not a directory: {bundle}"]

    validate_root_layout(bundle, errors)
    validate_manifest_parity(bundle, errors)
    manifest = load_manifest(bundle, errors)
    if manifest is not None:
        validate_manifest(manifest, errors)
        validate_public_prompts(manifest, discover_skill_names(REPOSITORY_ROOT), errors)
    validate_skill_layout(bundle, errors)
    validate_skill_parity(bundle, errors)
    return errors


def validate_public_prompts(manifest: dict[str, Any], names: tuple[str, ...], errors: list[str]) -> None:
    """Check the development bundle against its source. Historical ZIPs use their own manifest."""
    interface = manifest.get("interface")
    prompts = interface.get("defaultPrompt") if isinstance(interface, dict) else None
    if not isinstance(prompts, list):
        return  # Structural diagnostics belong to validate_manifest.
    if len(prompts) > 3:
        errors.append("plugin.json exceeds the three starter prompt limit")
    for prompt in prompts:
        if isinstance(prompt, str):
            references = re.findall(r"\$([\w-]+(?::[\w-]+)*)", prompt)
            if not references:
                errors.append("starter prompt must reference a public skill")
            for reference in references:
                if reference.removeprefix("frey-skills:") not in names:
                    errors.append(f"starter prompt references unavailable skill: {reference}")


def validate_root_layout(bundle: Path, errors: list[str]) -> None:
    expected_root_entries = {".codex-plugin", "skills"}
    actual_root_entries = {path.name for path in bundle.iterdir()}
    if actual_root_entries != expected_root_entries:
        errors.append(
            "bundle root must contain exactly .codex-plugin and skills; "
            f"found: {', '.join(sorted(actual_root_entries)) or '(none)'}"
        )

    plugin_root = bundle / ".codex-plugin"
    if not plugin_root.is_dir():
        errors.append("missing .codex-plugin/ directory")
        return
    actual_plugin_entries = {path.name for path in plugin_root.iterdir()}
    if actual_plugin_entries != {"plugin.json"}:
        errors.append(
            ".codex-plugin/ must contain exactly plugin.json; "
            f"found: {', '.join(sorted(actual_plugin_entries)) or '(none)'}"
        )


def validate_manifest_parity(bundle: Path, errors: list[str]) -> None:
    source = PLUGIN_TEMPLATE / ".codex-plugin" / "plugin.json"
    generated = bundle / ".codex-plugin" / "plugin.json"
    if not source.is_file():
        errors.append(f"missing canonical plugin manifest: {source}")
        return
    if not generated.is_file():
        return
    if source.read_bytes() != generated.read_bytes():
        errors.append(".codex-plugin/plugin.json differs from canonical template")


def load_manifest(bundle: Path, errors: list[str]) -> Optional[dict[str, Any]]:
    manifest_path = bundle / ".codex-plugin" / "plugin.json"
    if not manifest_path.is_file():
        errors.append("missing .codex-plugin/plugin.json")
        return None
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f".codex-plugin/plugin.json must be valid JSON: line {exc.lineno}, column {exc.colno}")
        return None
    except OSError as exc:
        errors.append(f"could not read .codex-plugin/plugin.json: {exc}")
        return None
    if not isinstance(manifest, dict):
        errors.append(".codex-plugin/plugin.json must contain a JSON object")
        return None
    return manifest


def validate_manifest(manifest: dict[str, Any], errors: list[str]) -> None:
    validate_no_todo_placeholders(manifest, "$", errors)

    for field in sorted(set(manifest) - ALLOWED_TOP_LEVEL_FIELDS):
        errors.append(f"plugin.json field {field!r} is not allowed in this generated bundle")
    for field in sorted(DISALLOWED_TOP_LEVEL_FIELDS & set(manifest)):
        errors.append(f"plugin.json must not declare {field!r}; this plugin ships skills only")

    require_exact_string(manifest, "name", "frey-skills", errors)
    require_non_empty_string(manifest, "version", errors)
    version = manifest.get("version")
    if isinstance(version, str) and SEMVER_PATTERN.fullmatch(version) is None:
        errors.append("plugin.json field 'version' must use strict semantic versioning")
    require_non_empty_string(manifest, "description", errors)
    require_exact_string(manifest, "homepage", EXPECTED_REPOSITORY_URL, errors)
    require_exact_string(manifest, "repository", EXPECTED_REPOSITORY_URL, errors)
    require_exact_string(manifest, "license", "MIT", errors)
    require_exact_string(manifest, "skills", "./skills/", errors)
    validate_keywords(manifest.get("keywords"), errors)
    validate_author(manifest.get("author"), errors)
    validate_interface(manifest.get("interface"), errors)


def validate_author(author: Any, errors: list[str]) -> None:
    if not isinstance(author, dict):
        errors.append("plugin.json field 'author' must be an object")
        return
    for field in sorted(set(author) - ALLOWED_AUTHOR_FIELDS):
        errors.append(f"plugin.json field 'author.{field}' is not allowed")
    require_exact_string(author, "name", "BlizzardBlast", errors, prefix="author")
    require_exact_string(author, "url", EXPECTED_AUTHOR_URL, errors, prefix="author")


def validate_keywords(value: Any, errors: list[str]) -> None:
    if not isinstance(value, list) or not all(isinstance(item, str) and item.strip() for item in value):
        errors.append("plugin.json field 'keywords' must be a non-empty array of strings")
        return
    missing = sorted(REQUIRED_KEYWORDS - set(value))
    if missing:
        errors.append(f"plugin.json field 'keywords' is missing discovery keywords: {', '.join(missing)}")


def validate_interface(interface: Any, errors: list[str]) -> None:
    if not isinstance(interface, dict):
        errors.append("plugin.json field 'interface' must be an object")
        return
    for field in sorted(set(interface) - ALLOWED_INTERFACE_FIELDS):
        errors.append(f"plugin.json field 'interface.{field}' is not allowed")
    for field in sorted(DISALLOWED_INTERFACE_FIELDS & set(interface)):
        errors.append(f"plugin.json must not declare visual asset field 'interface.{field}'")
    for field in sorted(REQUIRED_INTERFACE_FIELDS):
        if field == "capabilities":
            continue
        if field == "defaultPrompt":
            continue
        require_non_empty_string(interface, field, errors, prefix="interface")

    capabilities = interface.get("capabilities")
    if not isinstance(capabilities, list) or not all(
        isinstance(item, str) and item.strip() for item in capabilities
    ):
        errors.append("plugin.json field 'interface.capabilities' must be an array of strings")
    else:
        missing = sorted({"Review", "Write"} - set(capabilities))
        if missing:
            errors.append(f"plugin.json field 'interface.capabilities' must include: {', '.join(missing)}")

    prompts = interface.get("defaultPrompt")
    if not isinstance(prompts, list) or not prompts:
        errors.append("plugin.json field 'interface.defaultPrompt' must be a non-empty array")
    else:
        for index, prompt in enumerate(prompts):
            if not isinstance(prompt, str) or not prompt.strip():
                errors.append(f"plugin.json field 'interface.defaultPrompt[{index}]' must be a non-empty string")
            elif len(prompt) > 128:
                errors.append(f"plugin.json field 'interface.defaultPrompt[{index}]' must be 128 characters or fewer")


def validate_skill_layout(bundle: Path, errors: list[str]) -> None:
    expected_skills = discover_skill_names(REPOSITORY_ROOT)
    skills_root = bundle / "skills"
    if not skills_root.is_dir():
        errors.append("missing skills/ directory")
        return
    unexpected_skill_entries = [
        path.name
        for path in skills_root.iterdir()
        if path.name not in expected_skills or not path.is_dir() or path.is_symlink()
    ]
    if unexpected_skill_entries:
        errors.append(
            "skills/ must contain only these directories: "
            f"{', '.join(expected_skills)}; unexpected entries: {', '.join(sorted(unexpected_skill_entries))}"
        )

    actual_skills = sorted(path.name for path in skills_root.iterdir() if path.is_dir() and not path.is_symlink())
    expected_skills_sorted = sorted(expected_skills)
    if actual_skills != expected_skills_sorted:
        errors.append(
            "skills/ must contain exactly these directories: "
            f"{', '.join(expected_skills_sorted)}; found: {', '.join(actual_skills) or '(none)'}"
        )
    for skill_name in expected_skills:
        skill_file = skills_root / skill_name / "SKILL.md"
        if not skill_file.is_file():
            errors.append(f"missing expected skill file: skills/{skill_name}/SKILL.md")


def validate_skill_parity(bundle: Path, errors: list[str]) -> None:
    for skill_name in discover_skill_names(REPOSITORY_ROOT):
        source = REPOSITORY_ROOT / skill_name
        generated = bundle / "skills" / skill_name
        if not generated.is_dir():
            continue
        compare_trees(source, generated, f"skills/{skill_name}", errors)


def compare_trees(source: Path, generated: Path, label: str, errors: list[str]) -> None:
    source_dirs = {path for path in relative_directories(source) if not is_runtime_artifact(path)}
    generated_dirs = relative_directories(generated)
    if source_dirs != generated_dirs:
        errors.append(f"{label} directory layout does not match canonical source")

    source_files = {path for path in relative_files(source) if not is_runtime_artifact(path)}
    generated_files = relative_files(generated)
    if source_files != generated_files:
        missing = sorted(source_files - generated_files)
        extra = sorted(generated_files - source_files)
        if missing:
            errors.append(f"{label} is missing files: {format_paths(missing)}")
        if extra:
            errors.append(f"{label} contains extra files: {format_paths(extra)}")
        return

    for relative_file in sorted(source_files):
        if (source / relative_file).read_bytes() != (generated / relative_file).read_bytes():
            errors.append(f"{label}/{relative_file.as_posix()} differs from canonical source")


def validate_no_symlinks(bundle: Path, errors: list[str]) -> None:
    try:
        reject_symlinks(bundle)
    except (BuildError, OSError, RuntimeError) as exc:
        errors.append(str(exc))


def validate_no_todo_placeholders(value: Any, path: str, errors: list[str]) -> None:
    if isinstance(value, str):
        if "[TODO:" in value or "TODO_PLACEHOLDER" in value:
            errors.append(f"plugin.json value {path} contains a TODO placeholder")
        return
    if isinstance(value, list):
        for index, item in enumerate(value):
            validate_no_todo_placeholders(item, f"{path}[{index}]", errors)
        return
    if isinstance(value, dict):
        for key, item in value.items():
            validate_no_todo_placeholders(item, f"{path}.{key}", errors)


def require_exact_string(
    payload: dict[str, Any],
    key: str,
    expected: str,
    errors: list[str],
    *,
    prefix: Optional[str] = None,
) -> None:
    value = payload.get(key)
    field = f"{prefix}.{key}" if prefix else key
    if value != expected:
        errors.append(f"plugin.json field '{field}' must be {expected!r}")


def require_non_empty_string(
    payload: dict[str, Any],
    key: str,
    errors: list[str],
    *,
    prefix: Optional[str] = None,
) -> None:
    value = payload.get(key)
    field = f"{prefix}.{key}" if prefix else key
    if not isinstance(value, str) or not value.strip():
        errors.append(f"plugin.json field '{field}' must be a non-empty string")


def relative_files(root: Path) -> set[Path]:
    return {path.relative_to(root) for path in root.rglob("*") if path.is_file() and not path.is_symlink()}


def relative_directories(root: Path) -> set[Path]:
    return {path.relative_to(root) for path in root.rglob("*") if path.is_dir() and not path.is_symlink()}


def format_paths(paths: Iterable[Path]) -> str:
    return ", ".join(path.as_posix() for path in paths)


if __name__ == "__main__":
    raise SystemExit(main())
