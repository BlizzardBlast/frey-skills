#!/usr/bin/env python3
"""Validate repository-level skill metadata and source hygiene."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Iterable

import yaml

try:
    from scripts.documentation import bare_reference_text, validate_documentation
    from scripts.repository_layout import SourcePathError, authored_skill_dirs, validate_source_path
except ModuleNotFoundError:
    from documentation import bare_reference_text, validate_documentation
    from repository_layout import SourcePathError, authored_skill_dirs, validate_source_path


NAME_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
REFERENCE_PATTERN = re.compile(r"(?<![\w./-])(?:\./)?((?:references|scripts|evals)/[^\s`\"'<>]+)")
ALLOWED_SKILL_FIELDS = {
    "name",
    "description",
    "license",
    "compatibility",
    "allowed-tools",
    "metadata",
}
REFERENCE_SUFFIXES = {".json", ".md", ".yaml", ".yml"}
TEXT_SUFFIXES = {".cfg", ".ini", ".json", ".md", ".py", ".sh", ".toml", ".txt", ".yaml", ".yml"}
TEXT_FILENAMES = {".gitattributes", ".gitignore", "LICENSE"}
EXCLUDED_DIRS = {".git", ".venv", "__pycache__", ".pytest_cache", "dist", "eval-workspace", ".superpowers", ".omo"}


def parse_args(argv: list[str]) -> argparse.Namespace:
    repository_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=Path,
        default=repository_root,
        help="Repository root to validate. Defaults to this script's repository.",
    )
    return parser.parse_args(argv)


class Validator:
    def __init__(self, root: Path) -> None:
        self.root = root.resolve()
        self.errors: list[str] = []

    def add_error(self, path: Path, message: str) -> None:
        try:
            display_path = path.resolve().relative_to(self.root)
        except ValueError:
            display_path = path
        self.errors.append(f"{display_path.as_posix()}: {message}")

    def validate(self) -> int:
        if not self.root.exists() or not self.root.is_dir():
            self.add_error(self.root, "root does not exist or is not a directory")
            return 1

        try:
            skill_dirs = authored_skill_dirs(self.root)
            for skill_dir in skill_dirs:
                self.validate_skill(skill_dir)
            for path, message in validate_documentation(
                self.root, [path for path in self.walk_files(self.root) if path.suffix == ".md"],
                skill_dirs,
            ):
                self.add_error(path, message)
            self.validate_source_trailing_newlines()
        except SourcePathError as exc:
            self.add_error(self.root, str(exc))

        if self.errors:
            for error in self.errors:
                print(error, file=sys.stderr)
            return 1

        print(f"Repository validation passed: {self.root}")
        return 0

    def validate_skill(self, skill_dir: Path) -> None:
        skill_file = skill_dir / "SKILL.md"
        text = self.read_text(skill_file)
        if text is None:
            return

        self.validate_skill_line_count(skill_file, text)
        frontmatter = self.parse_frontmatter(skill_file, text)
        if frontmatter is not None:
            self.validate_skill_metadata(skill_dir, skill_file, frontmatter)
        self.validate_local_references(skill_dir)
        self.validate_openai_metadata(skill_dir)
        self.validate_evals(skill_dir)
        self.validate_eval_scorecards(skill_dir)

    def read_text(self, path: Path) -> str | None:
        try:
            validate_source_path(path, self.root)
            return path.read_text(encoding="utf-8")
        except UnicodeDecodeError as exc:
            self.add_error(path, f"must be valid UTF-8: {exc}")
        except (OSError, SourcePathError) as exc:
            self.add_error(path, f"could not be read: {exc}")
        return None

    def read_json_object(self, path: Path) -> dict[str, Any] | None:
        text = self.read_text(path)
        if text is None:
            return None
        try:
            data = json.loads(text)
        except json.JSONDecodeError as exc:
            self.add_error(path, f"invalid JSON: {exc.msg} at line {exc.lineno}, column {exc.colno}")
            return None
        if not isinstance(data, dict):
            self.add_error(path, "must parse to an object")
            return None
        return data

    def validate_skill_line_count(self, path: Path, text: str) -> None:
        if len(text.splitlines()) > 500:
            self.add_error(path, "must be 500 lines or fewer")

    def parse_frontmatter(self, path: Path, text: str) -> dict[str, Any] | None:
        lines = text.splitlines()
        if not lines or lines[0] != "---":
            self.add_error(path, "SKILL.md must start with YAML frontmatter delimited by ---")
            return None

        end_index: int | None = None
        for index, line in enumerate(lines[1:], start=1):
            if line == "---":
                end_index = index
                break
        if end_index is None:
            self.add_error(path, "frontmatter closing --- delimiter is missing")
            return None

        raw_frontmatter = "\n".join(lines[1:end_index])
        try:
            loaded = yaml.safe_load(raw_frontmatter)
        except yaml.YAMLError as exc:
            self.add_error(path, f"frontmatter YAML could not be parsed: {exc}")
            return None

        if not isinstance(loaded, dict):
            self.add_error(path, "frontmatter must parse to an object")
            return None
        if any(not isinstance(key, str) for key in loaded):
            self.add_error(path, "frontmatter keys must be strings")
            return None
        return loaded

    def validate_skill_metadata(self, skill_dir: Path, skill_file: Path, metadata: dict[str, Any]) -> None:
        name = metadata.get("name")
        description = metadata.get("description")

        if not isinstance(name, str) or not name.strip():
            self.add_error(skill_file, "frontmatter name must be a non-empty string")
        else:
            if len(name) > 64:
                self.add_error(skill_file, "frontmatter name must be 64 characters or fewer")
            if not NAME_PATTERN.fullmatch(name):
                self.add_error(
                    skill_file,
                    "frontmatter name must match ^[a-z0-9]+(?:-[a-z0-9]+)*$",
                )
            if name != skill_dir.name:
                self.add_error(skill_file, f"frontmatter name {name!r} must equal folder name {skill_dir.name!r}")

        if not isinstance(description, str) or not description.strip():
            self.add_error(skill_file, "frontmatter description must be a non-empty string")
        elif len(description) > 1024:
            self.add_error(skill_file, "frontmatter description must be 1024 characters or fewer")

        unknown_fields = sorted(set(metadata) - ALLOWED_SKILL_FIELDS)
        if unknown_fields:
            self.add_error(
                skill_file,
                "frontmatter contains unsupported fields: " + ", ".join(unknown_fields),
            )

        license_value = metadata.get("license")
        if license_value is not None and (not isinstance(license_value, str) or not license_value.strip()):
            self.add_error(skill_file, "frontmatter license must be a non-empty string when provided")

        compatibility = metadata.get("compatibility")
        if compatibility is not None:
            if not isinstance(compatibility, str):
                self.add_error(skill_file, "frontmatter compatibility must be a string")
            elif len(compatibility) > 500:
                self.add_error(skill_file, "frontmatter compatibility must be 500 characters or fewer")

        allowed_tools = metadata.get("allowed-tools")
        if allowed_tools is not None and not isinstance(allowed_tools, str):
            self.add_error(skill_file, "frontmatter allowed-tools must be a string")

        metadata_value = metadata.get("metadata")
        if metadata_value is not None:
            if not isinstance(metadata_value, dict):
                self.add_error(skill_file, "frontmatter metadata must be an object")
            else:
                for key, value in metadata_value.items():
                    if not isinstance(key, str) or not key.strip():
                        self.add_error(skill_file, "frontmatter metadata keys must be non-empty strings")
                    if isinstance(value, (dict, list)) or value is None:
                        self.add_error(
                            skill_file,
                            f"frontmatter metadata value for {key!r} must be a scalar",
                        )

    def validate_local_references(self, skill_dir: Path) -> None:
        for source_file in self.iter_skill_text_files(skill_dir):
            text = self.read_text(source_file)
            if text is None:
                continue
            if source_file.suffix == ".md":
                text = bare_reference_text(text)
            for reference in self.extract_local_references(text):
                self.validate_skill_relative_path(
                    skill_dir=skill_dir,
                    source_file=source_file,
                    relative_path=reference,
                    label="local reference",
                )

    def iter_skill_text_files(self, skill_dir: Path) -> Iterable[Path]:
        for path in self.walk_files(skill_dir):
            if path.suffix in REFERENCE_SUFFIXES:
                yield path

    def extract_local_references(self, text: str) -> set[str]:
        references: set[str] = set()
        for match in REFERENCE_PATTERN.finditer(text):
            references.add(match.group(1).rstrip(".,;:)]}"))
        return references

    def validate_skill_relative_path(
        self,
        *,
        skill_dir: Path,
        source_file: Path,
        relative_path: str,
        label: str,
    ) -> bool:
        if not relative_path or relative_path.startswith("/"):
            self.add_error(source_file, f"{label} {relative_path!r} must be relative to the skill directory")
            return False
        target = (skill_dir / relative_path).resolve()
        try:
            target.relative_to(skill_dir.resolve())
        except ValueError:
            self.add_error(source_file, f"{label} {relative_path!r} must stay below the skill directory")
            return False
        if not target.exists():
            self.add_error(source_file, f"{label} {relative_path!r} does not exist")
            return False
        return True

    def validate_openai_metadata(self, skill_dir: Path) -> None:
        metadata_file = skill_dir / "agents" / "openai.yaml"
        if not metadata_file.exists():
            return

        text = self.read_text(metadata_file)
        if text is None:
            return
        try:
            data = yaml.safe_load(text)
        except yaml.YAMLError as exc:
            self.add_error(metadata_file, f"YAML could not be parsed: {exc}")
            return
        if not isinstance(data, dict):
            self.add_error(metadata_file, "must parse to an object")
            return

        interface = data.get("interface")
        if not isinstance(interface, dict):
            self.add_error(metadata_file, "interface must be an object")
            interface = {}
        for key in ("display_name", "short_description", "default_prompt"):
            value = interface.get(key)
            if not isinstance(value, str) or not value.strip():
                self.add_error(metadata_file, f"interface.{key} must be a non-empty string")

        policy = data.get("policy")
        if not isinstance(policy, dict):
            self.add_error(metadata_file, "policy must be an object")
            policy = {}
        if not isinstance(policy.get("allow_implicit_invocation"), bool):
            self.add_error(metadata_file, "policy.allow_implicit_invocation must be a boolean")

    def validate_evals(self, skill_dir: Path) -> None:
        evals_file = skill_dir / "evals" / "evals.json"
        if not evals_file.exists():
            return

        data = self.read_json_object(evals_file)
        if data is None:
            return

        version = data.get("version")
        if version != 1:
            self.add_error(evals_file, "version must equal 1")

        skill_name = data.get("skill_name")
        if not isinstance(skill_name, str) or not skill_name.strip():
            self.add_error(evals_file, "skill_name must be a non-empty string")
        elif skill_name != skill_dir.name:
            self.add_error(evals_file, f"skill_name must equal folder name {skill_dir.name!r}")

        evals = data.get("evals")
        if not isinstance(evals, list) or not evals:
            self.add_error(evals_file, "evals must be a non-empty list")
            return

        seen_eval_ids: set[str] = set()
        for index, eval_case in enumerate(evals):
            label = f"evals[{index}]"
            if not isinstance(eval_case, dict):
                self.add_error(evals_file, f"{label} must be an object")
                continue
            for key in ("id", "prompt", "expected_output"):
                value = eval_case.get(key)
                if not isinstance(value, str) or not value.strip():
                    self.add_error(evals_file, f"{label}.{key} must be a non-empty string")

            eval_id = eval_case.get("id")
            if isinstance(eval_id, str) and eval_id.strip():
                if eval_id in seen_eval_ids:
                    self.add_error(evals_file, f"{label}.id duplicates {eval_id!r}")
                else:
                    seen_eval_ids.add(eval_id)
            files = eval_case.get("files")
            if not isinstance(files, list):
                self.add_error(evals_file, f"{label}.files must be a list")
            else:
                for file_index, relative_path in enumerate(files):
                    if not isinstance(relative_path, str) or not relative_path.strip():
                        self.add_error(evals_file, f"{label}.files[{file_index}] must be a non-empty string")
                        continue
                    self.validate_skill_relative_path(
                        skill_dir=skill_dir,
                        source_file=evals_file,
                        relative_path=relative_path,
                        label=f"{label}.files[{file_index}]",
                    )
            assertions = eval_case.get("assertions")
            if not isinstance(assertions, list) or not assertions:
                self.add_error(evals_file, f"{label}.assertions must be a non-empty list")
            else:
                for assertion_index, assertion in enumerate(assertions):
                    if not isinstance(assertion, str) or not assertion.strip():
                        self.add_error(
                            evals_file,
                            f"{label}.assertions[{assertion_index}] must be a non-empty string",
                        )

    def validate_eval_scorecards(self, skill_dir: Path) -> None:
        evals_file = skill_dir / "evals" / "evals.json"
        scorecards_dir = skill_dir / "evals" / "scorecards"
        if not scorecards_dir.is_dir():
            return
        scorecards = sorted(scorecards_dir.glob("*.json"))
        if not scorecards:
            return
        if not evals_file.is_file():
            self.add_error(scorecards_dir, "JSON scorecards require an evals/evals.json definition")
            return

        evals_data = self.read_json_object(evals_file)
        if evals_data is None:
            return
        eval_cases = evals_data.get("evals")
        if not isinstance(eval_cases, list):
            return
        expected_ids = {
            case.get("id")
            for case in eval_cases
            if isinstance(case, dict) and isinstance(case.get("id"), str) and case.get("id")
        }

        for scorecard_file in scorecards:
            data = self.read_json_object(scorecard_file)
            if data is None:
                continue
            version = data.get("version")
            if version == 2:
                self.validate_v2_scorecard(scorecard_file, skill_dir, data)
                continue
            if version != 1:
                self.add_error(scorecard_file, "version must equal 1 or 2")
            self.validate_v1_scorecard(scorecard_file, skill_dir, data, expected_ids)

    def validate_v1_scorecard(
        self,
        scorecard_file: Path,
        skill_dir: Path,
        data: dict[str, Any],
        expected_ids: set[str],
    ) -> None:
        if data.get("skill_name") != skill_dir.name:
            self.add_error(scorecard_file, f"skill_name must equal {skill_dir.name!r}")
        for key in ("model", "product_surface", "run_date", "skill_commit"):
            value = data.get(key)
            if not isinstance(value, str) or not value.strip():
                self.add_error(scorecard_file, f"{key} must be a non-empty string")

        results = data.get("results")
        if not isinstance(results, list) or not results:
            self.add_error(scorecard_file, "results must be a non-empty list")
            return

        seen_ids: set[str] = set()
        for index, result in enumerate(results):
            label = f"results[{index}]"
            if not isinstance(result, dict):
                self.add_error(scorecard_file, f"{label} must be an object")
                continue
            eval_id = result.get("eval_id")
            if not isinstance(eval_id, str) or not eval_id.strip():
                self.add_error(scorecard_file, f"{label}.eval_id must be a non-empty string")
            elif eval_id in seen_ids:
                self.add_error(scorecard_file, f"{label}.eval_id duplicates {eval_id!r}")
            else:
                seen_ids.add(eval_id)

            case_type = result.get("case_type")
            valid_case_type = isinstance(case_type, str) and case_type in {"trigger", "non-trigger"}
            if not valid_case_type:
                self.add_error(scorecard_file, f"{label}.case_type must be trigger or non-trigger")
            if result.get("trials") != 10:
                self.add_error(scorecard_file, f"{label}.trials must equal 10")
            numeric_fields = (
                "triggers",
                "accepted_activation",
                "assertion_passes",
                "assertion_denominator",
                "automatic_failures",
            )
            numeric_values: dict[str, int] = {}
            for key in numeric_fields:
                value = result.get(key)
                if not isinstance(value, int) or isinstance(value, bool) or value < 0 or value > 10:
                    self.add_error(scorecard_file, f"{label}.{key} must be an integer from 0 to 10")
                else:
                    numeric_values[key] = value

            triggers = numeric_values.get("triggers")
            accepted_activation = numeric_values.get("accepted_activation")
            assertion_passes = numeric_values.get("assertion_passes")
            assertion_denominator = numeric_values.get("assertion_denominator")
            automatic_failures = numeric_values.get("automatic_failures")

            if valid_case_type and triggers is not None:
                expected_accepted = triggers if case_type == "trigger" else 10 - triggers
                if accepted_activation is not None and accepted_activation != expected_accepted:
                    self.add_error(
                        scorecard_file,
                        f"{label}.accepted_activation must equal {expected_accepted} for its case type",
                    )
            if (
                accepted_activation is not None
                and assertion_denominator is not None
                and assertion_denominator != accepted_activation
            ):
                self.add_error(
                    scorecard_file,
                    f"{label}.assertion_denominator must equal accepted_activation",
                )
            if (
                assertion_passes is not None
                and assertion_denominator is not None
                and assertion_passes > assertion_denominator
            ):
                self.add_error(
                    scorecard_file,
                    f"{label}.assertion_passes must not exceed assertion_denominator",
                )

            trials = result.get("trials")
            if (
                automatic_failures is not None
                and isinstance(trials, int)
                and not isinstance(trials, bool)
                and automatic_failures > trials
            ):
                self.add_error(
                    scorecard_file,
                    f"{label}.automatic_failures must not exceed trials",
                )

            recorded_result = result.get("result")
            if not isinstance(recorded_result, str) or recorded_result not in {"pass", "fail"}:
                self.add_error(scorecard_file, f"{label}.result must be pass or fail")
            elif all(
                value is not None
                for value in (
                    accepted_activation,
                    assertion_passes,
                    assertion_denominator,
                    automatic_failures,
                )
            ):
                computed_pass = (
                    accepted_activation >= 9
                    and assertion_passes == assertion_denominator
                    and automatic_failures == 0
                )
                expected_result = "pass" if computed_pass else "fail"
                if recorded_result != expected_result:
                    self.add_error(
                        scorecard_file,
                        f"{label}.result must be {expected_result!r} for the recorded counts",
                    )

            notes = result.get("notes")
            if notes is not None and not isinstance(notes, str):
                self.add_error(scorecard_file, f"{label}.notes must be a string when provided")

        missing_ids = sorted(expected_ids - seen_ids)
        extra_ids = sorted(seen_ids - expected_ids)
        if missing_ids:
            self.add_error(scorecard_file, "missing eval IDs: " + ", ".join(missing_ids))
        if extra_ids:
            self.add_error(scorecard_file, "unknown eval IDs: " + ", ".join(extra_ids))

    def validate_v2_scorecard(
        self,
        scorecard_file: Path,
        skill_dir: Path,
        data: dict[str, Any],
    ) -> None:
        def is_number(value: Any) -> bool:
            return isinstance(value, (int, float)) and not isinstance(value, bool)

        def is_int(value: Any) -> bool:
            return isinstance(value, int) and not isinstance(value, bool)

        if data.get("skill_name") != skill_dir.name:
            self.add_error(scorecard_file, f"skill_name must equal {skill_dir.name!r}")
        for key in ("model", "harness", "run_date", "skill_commit", "campaign_id", "limitations"):
            value = data.get(key)
            if not isinstance(value, str) or not value.strip():
                self.add_error(scorecard_file, f"{key} must be a non-empty string")

        allowed_kinds = {
            "three-arm-optimization",
            "two-arm-optimization",
            "baseline-vs-skill",
            "routing-only",
        }
        evaluation_kind = data.get("evaluation_kind")
        if not isinstance(evaluation_kind, str) or evaluation_kind not in allowed_kinds:
            self.add_error(
                scorecard_file,
                "evaluation_kind must be one of " + ", ".join(sorted(allowed_kinds)),
            )

        cases = data.get("cases")
        if not isinstance(cases, list) or not cases:
            self.add_error(scorecard_file, "cases must be a non-empty list")
        else:
            seen_cases: set[str] = set()
            for index, case_id in enumerate(cases):
                if not isinstance(case_id, str) or not case_id.strip():
                    self.add_error(scorecard_file, f"cases[{index}] must be a non-empty string")
                elif case_id in seen_cases:
                    self.add_error(scorecard_file, f"cases[{index}] duplicates {case_id!r}")
                else:
                    seen_cases.add(case_id)

        if not isinstance(data.get("blind_graded"), bool):
            self.add_error(scorecard_file, "blind_graded must be a boolean")

        frozen_sha = data.get("frozen_grades_sha256")
        if frozen_sha is not None and (not isinstance(frozen_sha, str) or not frozen_sha.strip()):
            self.add_error(scorecard_file, "frozen_grades_sha256 must be a non-empty string when provided")

        arms = data.get("arms")
        allowed_arms = {"baseline", "original", "skill", "candidate"}
        if not isinstance(arms, dict) or not arms:
            self.add_error(scorecard_file, "arms must be a non-empty object")
        else:
            for arm_name, arm in arms.items():
                label = f"arms.{arm_name}"
                if arm_name not in allowed_arms:
                    self.add_error(scorecard_file, f"{label} is not an allowed arm name")
                if not isinstance(arm, dict):
                    self.add_error(scorecard_file, f"{label} must be an object")
                    continue
                trials = arm.get("trials")
                if not is_int(trials) or trials <= 0:
                    self.add_error(scorecard_file, f"{label}.trials must be a positive integer")
                    trials = None
                for count_key in ("completed", "fixture_passes", "critical_failures"):
                    count = arm.get(count_key)
                    if not is_int(count) or count < 0:
                        self.add_error(scorecard_file, f"{label}.{count_key} must be a non-negative integer")
                    elif trials is not None and count > trials:
                        self.add_error(scorecard_file, f"{label}.{count_key} must not exceed trials")
                for bounded_key, upper in (("mean_score", 100), ("mean_substantive_score", 85)):
                    score = arm.get(bounded_key)
                    if score is not None and (not is_number(score) or score < 0 or score > upper):
                        self.add_error(scorecard_file, f"{label}.{bounded_key} must be a number from 0 to {upper}")
                for non_neg_key in ("median_tokens", "mean_cost_usd"):
                    metric = arm.get(non_neg_key)
                    if metric is not None and (not is_number(metric) or metric < 0):
                        self.add_error(scorecard_file, f"{label}.{non_neg_key} must be a non-negative number")

        matched_deltas = data.get("matched_deltas")
        if matched_deltas is not None:
            if not isinstance(matched_deltas, dict):
                self.add_error(scorecard_file, "matched_deltas must be an object when provided")
            else:
                comparison = matched_deltas.get("comparison")
                if not isinstance(comparison, str) or not comparison.strip():
                    self.add_error(scorecard_file, "matched_deltas.comparison must be a non-empty string")
                for delta_key in (
                    "median_token_delta_pct",
                    "median_cost_delta_pct",
                    "mean_cost_delta_pct",
                    "median_output_bytes_delta_pct",
                    "median_latency_delta_pct",
                    "mean_score_delta",
                    "mean_substantive_delta",
                ):
                    delta = matched_deltas.get(delta_key)
                    if delta is not None and not is_number(delta):
                        self.add_error(scorecard_file, f"matched_deltas.{delta_key} must be a number when provided")

        activation_eval = data.get("activation_eval")
        if activation_eval is not None:
            if not isinstance(activation_eval, dict):
                self.add_error(scorecard_file, "activation_eval must be an object when provided")
            else:
                for key in ("campaign_id", "skill_commit"):
                    value = activation_eval.get(key)
                    if not isinstance(value, str) or not value.strip():
                        self.add_error(scorecard_file, f"activation_eval.{key} must be a non-empty string")
                for key in ("index_desc_limit", "prompts_total"):
                    value = activation_eval.get(key)
                    if not is_int(value) or value <= 0:
                        self.add_error(scorecard_file, f"activation_eval.{key} must be a positive integer")
                counts: dict[str, int] = {}
                for key in ("tp", "fp", "fn"):
                    value = activation_eval.get(key)
                    if not is_int(value) or value < 0:
                        self.add_error(scorecard_file, f"activation_eval.{key} must be a non-negative integer")
                    else:
                        counts[key] = value
                prompts_total = activation_eval.get("prompts_total")
                if (
                    is_int(prompts_total)
                    and prompts_total > 0
                    and len(counts) == 3
                    and counts["tp"] + counts["fp"] + counts["fn"] > prompts_total
                ):
                    self.add_error(
                        scorecard_file,
                        "activation_eval tp + fp + fn must not exceed prompts_total",
                    )
                for rate_key in ("precision", "recall"):
                    rate = activation_eval.get(rate_key)
                    if not is_number(rate) or rate < 0 or rate > 1:
                        self.add_error(scorecard_file, f"activation_eval.{rate_key} must be a number from 0 to 1")
                if len(counts) == 3:
                    precision = activation_eval.get("precision")
                    recall = activation_eval.get("recall")
                    if is_number(precision) and counts["tp"] + counts["fp"] > 0:
                        expected_precision = counts["tp"] / (counts["tp"] + counts["fp"])
                        if abs(precision - expected_precision) > 0.002:
                            self.add_error(
                                scorecard_file,
                                "activation_eval.precision does not match tp / (tp + fp)",
                            )
                    if is_number(recall) and counts["tp"] + counts["fn"] > 0:
                        expected_recall = counts["tp"] / (counts["tp"] + counts["fn"])
                        if abs(recall - expected_recall) > 0.002:
                            self.add_error(
                                scorecard_file,
                                "activation_eval.recall does not match tp / (tp + fn)",
                            )

        notes = data.get("notes")
        if notes is not None and not isinstance(notes, str):
            self.add_error(scorecard_file, "notes must be a string when provided")

    def validate_source_trailing_newlines(self) -> None:
        for path in self.walk_files(self.root):
            if path.suffix not in TEXT_SUFFIXES and path.name not in TEXT_FILENAMES:
                continue
            self.validate_exactly_one_trailing_newline(path)

    def validate_exactly_one_trailing_newline(self, path: Path) -> None:
        try:
            content = path.read_bytes()
        except OSError as exc:
            self.add_error(path, f"could not be read: {exc}")
            return
        normalized = content.replace(b"\r\n", b"\n")
        if not normalized.endswith(b"\n") or normalized.endswith(b"\n\n"):
            self.add_error(path, "must end with exactly one trailing newline")

    def walk_files(self, root: Path) -> Iterable[Path]:
        stack = [root]
        while stack:
            current = stack.pop()
            try:
                children = sorted(current.iterdir(), key=lambda path: path.name, reverse=True)
            except OSError as exc:
                self.add_error(current, f"could not be listed: {exc}")
                continue
            for child in children:
                if child.name in EXCLUDED_DIRS and child.is_dir():
                    continue
                try:
                    validate_source_path(child, self.root)
                except SourcePathError as exc:
                    self.add_error(child, str(exc))
                    continue
                if child.is_dir():
                    stack.append(child)
                elif child.is_file():
                    yield child


def main(argv: list[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    return Validator(args.root).validate()


if __name__ == "__main__":
    raise SystemExit(main())
