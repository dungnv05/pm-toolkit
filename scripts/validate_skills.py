#!/usr/bin/env python3
"""Validate pm-toolkit skills manifest, marketplace.json, SKILL.md files, and public-repo hygiene.

Uses Python 3 standard library only.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

VALID_PACKS = ("core", "pm", "brse", "pjm", "tpm")
VALID_ROLES = ("pm", "brse", "pjm", "tpm")
VALID_STATUSES = ("planned", "ready")
MAX_SKILL_LINES = 250

REQUIRED_SECTIONS = (
    "Purpose",
    "When to Use",
    "Inputs",
    "Step-by-Step Workflow",
    "Output Template",
    "Quality Checklist",
    "Anti-Patterns",
    "Next Skills",
)

SKILL_NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
XML_TAG_RE = re.compile(r"<\/?[A-Za-z][A-Za-z0-9_-]*(?:\s[^>]*)?>")

# Construct hygiene patterns dynamically so this file does not self-trigger.
HYGIENE_RULES: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("windows-user-path", re.compile(r"[A-Za-z]:\\" + "Users" + r"\\")),
    ("macos-user-path", re.compile(r"(?<![A-Za-z0-9_])/" + "Users" + r"/[A-Za-z0-9._-]+")),
    ("private-email", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")),
    ("github-token", re.compile(r"\b(?:gh" + r"p_|gh" + r"o_|gh" + r"u_|gh" + r"s_|github_" + r"pat_)[A-Za-z0-9_]{10,}\b")),
    ("aws-access-key", re.compile(r"\bAK" + r"IA[0-9A-Z]{16}\b")),
    ("openai-key", re.compile(r"\bsk" + r"-(?:proj-)?[A-Za-z0-9]{20,}\b")),
    ("private-key-header", re.compile(r"-----BEGIN [A-Z ]*PRIVATE" + r" KEY-----")),
)

HYGIENE_TARGETS = (".claude-plugin", "skills", "roles", "templates", "scripts", "README.md")
TEXT_EXTENSIONS = {".md", ".json", ".py", ".yml", ".yaml", ".txt"}


def _unquote(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in ('"', "'"):
        return value[1:-1]
    return value


def parse_frontmatter(text: str) -> tuple[dict[str, Any] | None, str, list[str]]:
    """Parse minimal YAML frontmatter from a SKILL.md file using stdlib only."""
    errors: list[str] = []
    normalized = text.replace("\r\n", "\n")
    if not normalized.startswith("---\n"):
        return None, normalized, ["Missing opening '---' frontmatter delimiter."]

    end_idx = normalized.find("\n---\n", 4)
    if end_idx == -1:
        if normalized.endswith("\n---"):
            end_idx = len(normalized) - 4
            body = ""
        else:
            return None, normalized, ["Missing closing '---' frontmatter delimiter."]
    else:
        body = normalized[end_idx + 5 :]

    raw_fm = normalized[4:end_idx]
    data: dict[str, Any] = {}
    current_map: dict[str, Any] | None = None
    current_list_key: str | None = None

    for line_no, raw_line in enumerate(raw_fm.splitlines(), start=2):
        if not raw_line.strip() or raw_line.lstrip().startswith("#"):
            continue
        indent = len(raw_line) - len(raw_line.lstrip(" "))
        stripped = raw_line.strip()

        if indent == 0:
            current_map = None
            current_list_key = None
            if ":" not in stripped:
                errors.append(f"Frontmatter line {line_no}: expected 'key: value'.")
                continue
            key, val = stripped.split(":", 1)
            key = key.strip()
            val = val.strip()
            if not val:
                data[key] = {}
                current_map = data[key]
            elif val.startswith("[") and val.endswith("]"):
                items = [_unquote(i) for i in val[1:-1].split(",") if i.strip()]
                data[key] = items
            else:
                data[key] = _unquote(val)
        elif indent >= 2 and current_map is not None:
            if stripped.startswith("- "):
                if current_list_key is None:
                    errors.append(f"Frontmatter line {line_no}: unexpected list item.")
                    continue
                current_map[current_list_key].append(_unquote(stripped[2:]))
            elif ":" in stripped:
                key, val = stripped.split(":", 1)
                key = key.strip()
                val = val.strip()
                if not val:
                    current_map[key] = []
                    current_list_key = key
                elif val.startswith("[") and val.endswith("]"):
                    current_map[key] = [_unquote(i) for i in val[1:-1].split(",") if i.strip()]
                    current_list_key = None
                else:
                    current_map[key] = _unquote(val)
                    current_list_key = None
            else:
                errors.append(f"Frontmatter line {line_no}: invalid nested entry.")
        else:
            errors.append(f"Frontmatter line {line_no}: unexpected indentation.")

    return data, body, errors


def validate_manifest(repo_root: Path) -> tuple[dict[str, dict[str, Any]], list[str]]:
    errors: list[str] = []
    manifest_path = repo_root / "roles" / "manifest.json"
    if not manifest_path.is_file():
        return {}, [f"Missing manifest: {manifest_path}"]

    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return {}, [f"Invalid JSON in roles/manifest.json: {exc}"]

    if not isinstance(manifest, dict):
        return {}, ["roles/manifest.json root must be a JSON object."]

    for field in ("schema_version", "standard", "license", "packs", "skills"):
        if field not in manifest:
            errors.append(f"roles/manifest.json missing required top-level field '{field}'.")

    if manifest.get("license") != "MIT":
        errors.append("roles/manifest.json 'license' must be 'MIT'.")

    packs = manifest.get("packs")
    if not isinstance(packs, dict):
        errors.append("roles/manifest.json 'packs' must be an object.")
    else:
        for pack_id in VALID_PACKS:
            if pack_id not in packs:
                errors.append(f"roles/manifest.json missing pack definition '{pack_id}'.")

    skills_raw = manifest.get("skills")
    if not isinstance(skills_raw, list) or not skills_raw:
        errors.append("roles/manifest.json 'skills' must be a non-empty list.")
        return {}, errors

    skills_by_id: dict[str, dict[str, Any]] = {}
    for idx, entry in enumerate(skills_raw):
        prefix = f"roles/manifest.json skills[{idx}]"
        if not isinstance(entry, dict):
            errors.append(f"{prefix}: must be an object.")
            continue

        skill_id = entry.get("id")
        if not isinstance(skill_id, str) or not skill_id:
            errors.append(f"{prefix}: missing or invalid 'id'.")
            continue
        if len(skill_id) > 64 or not SKILL_NAME_RE.match(skill_id):
            errors.append(f"{prefix} ({skill_id}): id must be lowercase kebab-case <= 64 chars.")
        if skill_id in skills_by_id:
            errors.append(f"{prefix} ({skill_id}): duplicate skill id.")
        skills_by_id[skill_id] = entry

        pack = entry.get("pack")
        if pack not in VALID_PACKS:
            errors.append(f"{prefix} ({skill_id}): invalid pack '{pack}'.")

        roles = entry.get("roles")
        if not isinstance(roles, list) or not roles or any(r not in VALID_ROLES for r in roles):
            errors.append(f"{prefix} ({skill_id}): 'roles' must be a non-empty list of valid roles.")

        status = entry.get("status")
        if status not in VALID_STATUSES:
            errors.append(f"{prefix} ({skill_id}): invalid status '{status}'.")

        summary = entry.get("summary")
        if not isinstance(summary, str) or not summary.strip():
            errors.append(f"{prefix} ({skill_id}): missing or empty 'summary'.")

        expected_path = f"skills/{skill_id}/SKILL.md"
        if entry.get("path") != expected_path:
            errors.append(f"{prefix} ({skill_id}): path must be '{expected_path}'.")

    return skills_by_id, errors


def validate_marketplace(repo_root: Path, skills_by_id: dict[str, dict[str, Any]]) -> list[str]:
    errors: list[str] = []
    mp_path = repo_root / ".claude-plugin" / "marketplace.json"
    if not mp_path.is_file():
        return ["Missing Claude Code marketplace manifest: .claude-plugin/marketplace.json"]

    try:
        mp = json.loads(mp_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"Invalid JSON in .claude-plugin/marketplace.json: {exc}"]

    if not isinstance(mp, dict):
        return [".claude-plugin/marketplace.json root must be a JSON object."]

    name = mp.get("name")
    if not isinstance(name, str) or not name.strip():
        errors.append(".claude-plugin/marketplace.json missing or empty 'name'.")

    owner = mp.get("owner")
    if not isinstance(owner, dict) or not isinstance(owner.get("name"), str) or not owner.get("name", "").strip():
        errors.append(".claude-plugin/marketplace.json 'owner.name' must be a non-empty string.")

    metadata = mp.get("metadata")
    if not isinstance(metadata, dict):
        errors.append(".claude-plugin/marketplace.json missing 'metadata' object.")
    else:
        if not isinstance(metadata.get("description"), str) or not metadata.get("description", "").strip():
            errors.append(".claude-plugin/marketplace.json 'metadata.description' must be a non-empty string.")
        if not isinstance(metadata.get("version"), str) or not metadata.get("version", "").strip():
            errors.append(".claude-plugin/marketplace.json 'metadata.version' must be a non-empty string.")
        if metadata.get("license") != "MIT":
            errors.append(".claude-plugin/marketplace.json 'metadata.license' must be 'MIT'.")

    plugins = mp.get("plugins")
    if not isinstance(plugins, list) or not plugins:
        errors.append(".claude-plugin/marketplace.json 'plugins' must be a non-empty list.")
        return errors

    expected_pack_skills: dict[str, set[str]] = {pack: set() for pack in VALID_PACKS}
    for skill_id, entry in skills_by_id.items():
        pack = entry.get("pack")
        if pack in expected_pack_skills:
            expected_pack_skills[pack].add(skill_id)

    seen_plugins: set[str] = set()
    for idx, plugin in enumerate(plugins):
        prefix = f".claude-plugin/marketplace.json plugins[{idx}]"
        if not isinstance(plugin, dict):
            errors.append(f"{prefix}: must be an object.")
            continue

        p_name = plugin.get("name")
        if p_name not in VALID_PACKS:
            errors.append(f"{prefix}: plugin 'name' must be one of {VALID_PACKS}, got '{p_name}'.")
            continue
        if p_name in seen_plugins:
            errors.append(f"{prefix} ({p_name}): duplicate plugin entry.")
        seen_plugins.add(p_name)

        if not isinstance(plugin.get("description"), str) or not plugin.get("description", "").strip():
            errors.append(f"{prefix} ({p_name}): missing or empty 'description'.")
        source = plugin.get("source")
        if not isinstance(source, str) or not source.strip():
            errors.append(f"{prefix} ({p_name}): missing or empty 'source'.")
        else:
            source_stripped = source.strip()
            source_lower = source_stripped.lower()
            if source_lower.startswith(("http://", "https://")):
                errors.append(f"{prefix} ({p_name}): 'source' must be a local path, not a remote URL.")
            elif ".." in Path(source_stripped.replace("\\", "/")).parts:
                errors.append(f"{prefix} ({p_name}): 'source' must not contain path traversal ('..').")
        if plugin.get("license") != "MIT":
            errors.append(f"{prefix} ({p_name}): 'license' must be 'MIT'.")

        p_skills = plugin.get("skills")
        if not isinstance(p_skills, list) or any(not isinstance(s, str) or not s.strip() for s in p_skills):
            errors.append(f"{prefix} ({p_name}): 'skills' must be a list of non-empty skill IDs.")
        else:
            if len(p_skills) != len(set(p_skills)):
                errors.append(f"{prefix} ({p_name}): 'skills' contains duplicate skill IDs.")
            if skills_by_id and set(p_skills) != expected_pack_skills[p_name]:
                errors.append(
                    f"{prefix} ({p_name}): 'skills' does not match roles/manifest.json pack '{p_name}'."
                )

    for pack_id in VALID_PACKS:
        if pack_id not in seen_plugins:
            errors.append(f".claude-plugin/marketplace.json missing plugin entry for pack '{pack_id}'.")

    return errors


def validate_skill_file(skill_file: Path) -> list[str]:
    errors: list[str] = []
    folder_name = skill_file.parent.name
    rel = f"skills/{folder_name}/SKILL.md"

    try:
        content = skill_file.read_text(encoding="utf-8")
    except OSError as exc:
        return [f"{rel}: unable to read file: {exc}"]

    line_count = len(content.splitlines())
    if line_count > MAX_SKILL_LINES:
        errors.append(f"{rel}: exceeds {MAX_SKILL_LINES}-line progressive disclosure budget ({line_count} lines).")

    fm, body, fm_errors = parse_frontmatter(content)
    if fm_errors or fm is None:
        return errors + [f"{rel}: {err}" for err in fm_errors]

    name = fm.get("name")
    if not isinstance(name, str) or not name:
        errors.append(f"{rel}: frontmatter missing 'name'.")
    else:
        if len(name) > 64 or not SKILL_NAME_RE.match(name):
            errors.append(f"{rel}: 'name' must match a-z0-9- and be <= 64 chars.")
        if name != folder_name:
            errors.append(f"{rel}: frontmatter name '{name}' does not match folder '{folder_name}'.")

    description = fm.get("description")
    if not isinstance(description, str) or not description.strip():
        errors.append(f"{rel}: frontmatter missing 'description'.")
    else:
        if len(description) > 1024:
            errors.append(f"{rel}: 'description' exceeds 1024 characters.")
        if XML_TAG_RE.search(description):
            errors.append(f"{rel}: 'description' must not contain XML/HTML tags.")
        if "Use when" not in description:
            errors.append(f"{rel}: 'description' must include a 'Use when' trigger clause.")
        if "Do not use when" not in description:
            errors.append(f"{rel}: 'description' must include a 'Do not use when' negative trigger clause.")

    if fm.get("license") != "MIT":
        errors.append(f"{rel}: frontmatter 'license' must be 'MIT'.")

    metadata = fm.get("metadata")
    if not isinstance(metadata, dict):
        errors.append(f"{rel}: frontmatter missing 'metadata' object.")
    else:
        if metadata.get("pack") not in VALID_PACKS:
            errors.append(f"{rel}: metadata.pack must be one of {VALID_PACKS}.")
        roles = metadata.get("roles")
        if not isinstance(roles, list) or not roles or any(r not in VALID_ROLES for r in roles):
            errors.append(f"{rel}: metadata.roles must be a non-empty list of valid roles.")
        version = metadata.get("version")
        if not isinstance(version, str) or not version.strip():
            errors.append(f"{rel}: metadata.version must be a non-empty string.")

    headings = {m.group(1).strip() for m in re.finditer(r"^##\s+(.+?)\s*$", body, re.MULTILINE)}
    for section in REQUIRED_SECTIONS:
        if section not in headings:
            errors.append(f"{rel}: missing required section '## {section}'.")

    return errors


def validate_disk_sync(repo_root: Path, skills_by_id: dict[str, dict[str, Any]]) -> list[str]:
    errors: list[str] = []
    skills_dir = repo_root / "skills"
    disk_skills: dict[str, Path] = {}

    if skills_dir.is_dir():
        for child in sorted(skills_dir.iterdir()):
            if child.is_dir():
                skill_md = child / "SKILL.md"
                if skill_md.is_file():
                    disk_skills[child.name] = skill_md

    for skill_id, entry in sorted(skills_by_id.items()):
        status = entry.get("status")
        if status == "ready" and skill_id not in disk_skills:
            errors.append(f"Disk sync: manifest skill '{skill_id}' is 'ready' but skills/{skill_id}/SKILL.md is missing.")
        elif status == "planned" and skill_id in disk_skills:
            errors.append(f"Disk sync: manifest skill '{skill_id}' is 'planned' but skills/{skill_id}/SKILL.md exists on disk.")

    for folder_name, skill_md in sorted(disk_skills.items()):
        if folder_name not in skills_by_id:
            errors.append(f"Disk sync: unregistered skill on disk 'skills/{folder_name}/SKILL.md' (not in roles/manifest.json).")
        errors.extend(validate_skill_file(skill_md))

    return errors


def validate_hygiene(repo_root: Path) -> list[str]:
    errors: list[str] = []
    files_to_scan: list[Path] = []

    for target in HYGIENE_TARGETS:
        path = repo_root / target
        if path.is_file():
            files_to_scan.append(path)
        elif path.is_dir():
            for file_path in sorted(path.rglob("*")):
                if file_path.is_file() and file_path.suffix.lower() in TEXT_EXTENSIONS:
                    files_to_scan.append(file_path)

    for file_path in files_to_scan:
        rel = file_path.relative_to(repo_root).as_posix()
        try:
            lines = file_path.read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeDecodeError):
            continue
        for line_no, line in enumerate(lines, start=1):
            for rule_name, pattern in HYGIENE_RULES:
                if pattern.search(line):
                    # Report rule, file, and line only; never print matched secret values.
                    errors.append(f"Hygiene violation ({rule_name}): {rel}:{line_no}")

    return errors


def validate_repo(repo_root: Path) -> list[str]:
    errors: list[str] = []
    skills_by_id, manifest_errors = validate_manifest(repo_root)
    errors.extend(manifest_errors)
    errors.extend(validate_marketplace(repo_root, skills_by_id))
    if skills_by_id:
        errors.extend(validate_disk_sync(repo_root, skills_by_id))
    errors.extend(validate_hygiene(repo_root))
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate pm-toolkit skills, manifest, marketplace, and hygiene.")
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Repository root directory (default: parent of scripts/).",
    )
    args = parser.parse_args(argv)
    errors = validate_repo(args.root.resolve())
    if errors:
        print(f"VALIDATION FAILED ({len(errors)} issue(s)):")
        for err in errors:
            print(f"  - {err}")
        return 1
    print("VALIDATION PASSED: manifest, marketplace, skills, disk sync, and hygiene checks OK.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
