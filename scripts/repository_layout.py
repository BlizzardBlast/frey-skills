#!/usr/bin/env python3
"""Shared discovery rules for canonical skill directories."""

from __future__ import annotations

from pathlib import Path


EXCLUDED_ROOT_DIRS = {
    ".git",
    ".venv",
    ".omo",
    ".superpowers",
    "dist",
    "eval-workspace",
    "plugin-template",
}


class SourcePathError(ValueError):
    """A canonical source path is linked or escapes the repository."""


def validate_source_path(path: Path, repository_root: Path) -> None:
    """Require a repository-owned path without symlink or junction traversal."""
    absolute_path = path.absolute()
    try:
        absolute_path.relative_to(repository_root.resolve())
    except ValueError as exc:
        raise SourcePathError(f"canonical source must stay below the repository: {path}") from exc
    try:
        linked = absolute_path.is_symlink() or absolute_path.resolve() != absolute_path
    except (OSError, RuntimeError) as exc:
        raise SourcePathError(f"canonical source cannot be resolved safely: {path}") from exc
    if linked:
        raise SourcePathError(f"canonical source must not traverse a symlink or junction: {path}")


def is_runtime_artifact(relative_path: Path) -> bool:
    """Identify local Python/test caches that are not distributable skill source."""
    return bool({"__pycache__", ".pytest_cache"}.intersection(relative_path.parts)) or relative_path.suffix in {".pyc", ".pyo"}


def is_plugin_excluded(relative_path: Path) -> bool:
    """Exclude runtime caches and skill evaluation suites from generated plugin bundles."""
    return is_runtime_artifact(relative_path) or relative_path.parts[:1] == ("evals",)


def discover_skill_names(repository_root: Path) -> tuple[str, ...]:
    """Return public skill names, or names immediately below a supplied container."""
    root = repository_root.resolve()
    names = []
    for child in sorted(root.iterdir(), key=lambda path: path.name):
        if child.name in EXCLUDED_ROOT_DIRS or not child.is_dir() or not (child / "SKILL.md").is_file():
            continue
        validate_source_path(child, root)
        validate_source_path(child / "SKILL.md", root)
        names.append(child.name)
    return tuple(names)


def authored_skill_dirs(repository_root: Path) -> tuple[Path, ...]:
    """Validate every authored skill while keeping root discovery public-only."""
    root = repository_root.resolve()
    maintainer = root / "maintainer"
    validate_source_path(maintainer, root)
    public = discover_skill_names(root)
    if not public:
        raise SourcePathError("no canonical skills found at the repository root")
    paths = tuple(root / name for name in public)
    if not maintainer.exists():
        return paths
    if not maintainer.is_dir() or "maintainer" in public:
        raise SourcePathError("maintainer must be a directory of separate skills")
    maintainer_names = discover_skill_names(maintainer)
    duplicates = set(public).intersection(maintainer_names)
    if duplicates:
        raise SourcePathError(f"duplicate public and maintainer skill names: {sorted(duplicates)}")
    return paths + tuple(maintainer / name for name in maintainer_names)
