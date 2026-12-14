#!/usr/bin/env python3
"""Unit tests for scripts/validate_skills.py using Python 3 stdlib only."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from validate_skills import VALID_PACKS, validate_repo


def _make_valid_manifest(skills: list[dict] | None = None) -> dict:
    if skills is None:
        skills = [
            {
                "id": "stakeholder-discovery",
                "pack": "core",
                "roles": ["pm", "brse", "pjm", "tpm"],
                "status": "planned",
                "summary": "Map stakeholders and decision authority.",
                "path": "skills/stakeholder-discovery/SKILL.md",
            }
        ]
    return {
        "schema_version": "1.1.0",
        "standard": "agentskills.io",
        "license": "MIT",
        "packs": {
            "core": {"name": "Core", "description": "Core pack"},
            "pm": {"name": "PM", "description": "PM pack"},
            "brse": {"name": "BrSE", "description": "BrSE pack"},
            "pjm": {"name": "PjM", "description": "PjM pack"},
            "tpm": {"name": "TPM", "description": "TPM pack"},
        },
        "skills": skills,
    }


def _make_valid_marketplace(manifest: dict) -> dict:
    pack_skills: dict[str, list[str]] = {pack: [] for pack in VALID_PACKS}
    for entry in manifest.get("skills", []):
        pack = entry.get("pack")
        if pack in pack_skills:
            pack_skills[pack].append(entry["id"])

    return {
        "name": "pm-toolkit",
        "owner": {"name": "dungnv05", "url": "https://github.com/dungnv05"},
        "metadata": {
            "description": "Unified 4-role AI skill kit.",
            "version": "1.1.0",
            "license": "MIT",
        },
        "plugins": [
            {
                "name": pack,
                "description": f"{pack} pack description.",
                "source": "./skills",
                "license": "MIT",
                "skills": pack_skills[pack],
            }
            for pack in VALID_PACKS
        ],
    }


def _make_valid_skill_md(
    name: str = "sample-skill",
    description: str = (
        "Produces a structured deliverable. Use when planning scope or aligning teams. "
        "Do not use when sibling-skill is a better fit."
    ),
    license_name: str = "MIT",
    pack: str = "core",
    include_next_skills: bool = True,
    extra_lines: int = 0,
) -> str:
    next_skills_block = "\n## Next Skills\n- `acceptance-criteria`: Hand off to verify outputs.\n" if include_next_skills else ""
    padding = ("\n" + "\n".join(f"- Detail line {i}" for i in range(extra_lines))) if extra_lines > 0 else ""
    return f"""---
name: {name}
description: {description}
license: {license_name}
metadata:
  pack: {pack}
  roles:
    - pm
    - tpm
  version: "1.0.0"
---

# Sample Skill

## Purpose
Deliver a clear result.

## When to Use
Use during planning.

## Inputs
Context and constraints.

## Step-by-Step Workflow
1. Gather context.

## Output Template
Structured markdown.

## Quality Checklist
- [ ] Complete.

## Anti-Patterns
- Skipping verification.
{next_skills_block}{padding}"""


def _write_repo(
    root: Path,
    manifest: dict,
    skill_files: dict[str, str] | None = None,
    readme: str = "# Toolkit\n",
    marketplace: dict | None = None,
    include_marketplace: bool = True,
) -> None:
    (root / "roles").mkdir(parents=True, exist_ok=True)
    (root / "skills").mkdir(parents=True, exist_ok=True)
    (root / "templates").mkdir(parents=True, exist_ok=True)
    (root / "scripts").mkdir(parents=True, exist_ok=True)
    (root / "README.md").write_text(readme, encoding="utf-8")
    (root / "roles" / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    if include_marketplace:
        mp_data = marketplace if marketplace is not None else _make_valid_marketplace(manifest)
        (root / ".claude-plugin").mkdir(parents=True, exist_ok=True)
        (root / ".claude-plugin" / "marketplace.json").write_text(json.dumps(mp_data, indent=2), encoding="utf-8")
    for folder, content in (skill_files or {}).items():
        skill_dir = root / "skills" / folder
        skill_dir.mkdir(parents=True, exist_ok=True)
        (skill_dir / "SKILL.md").write_text(content, encoding="utf-8")


class TestValidateSkills(unittest.TestCase):
    def test_pass_planned_and_ready_skills(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = _make_valid_manifest(
                [
                    {
                        "id": "stakeholder-discovery",
                        "pack": "core",
                        "roles": ["pm", "brse", "pjm", "tpm"],
                        "status": "planned",
                        "summary": "Planned skill.",
                        "path": "skills/stakeholder-discovery/SKILL.md",
                    },
                    {
                        "id": "sample-skill",
                        "pack": "core",
                        "roles": ["pm", "tpm"],
                        "status": "ready",
                        "summary": "Ready skill.",
                        "path": "skills/sample-skill/SKILL.md",
                    },
                ]
            )
            _write_repo(root, manifest, {"sample-skill": _make_valid_skill_md("sample-skill")})
            self.assertEqual(validate_repo(root), [])

    def test_fail_bad_frontmatter_license(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = _make_valid_manifest(
                [
                    {
                        "id": "sample-skill",
                        "pack": "core",
                        "roles": ["pm"],
                        "status": "ready",
                        "summary": "Ready skill.",
                        "path": "skills/sample-skill/SKILL.md",
                    }
                ]
            )
            _write_repo(
                root,
                manifest,
                {"sample-skill": _make_valid_skill_md("sample-skill", license_name="Proprietary")},
            )
            errors = validate_repo(root)
            self.assertTrue(any("license" in e for e in errors), errors)

    def test_fail_folder_mismatch(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = _make_valid_manifest(
                [
                    {
                        "id": "sample-skill",
                        "pack": "core",
                        "roles": ["pm"],
                        "status": "ready",
                        "summary": "Ready skill.",
                        "path": "skills/sample-skill/SKILL.md",
                    }
                ]
            )
            _write_repo(root, manifest, {"sample-skill": _make_valid_skill_md("wrong-name")})
            errors = validate_repo(root)
            self.assertTrue(any("does not match folder" in e for e in errors), errors)

    def test_fail_xml_tag_in_description(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = _make_valid_manifest(
                [
                    {
                        "id": "sample-skill",
                        "pack": "core",
                        "roles": ["pm"],
                        "status": "ready",
                        "summary": "Ready skill.",
                        "path": "skills/sample-skill/SKILL.md",
                    }
                ]
            )
            bad_desc = "Contains <script>alert(1)</script> tag. Use when testing. Do not use when prod."
            _write_repo(root, manifest, {"sample-skill": _make_valid_skill_md("sample-skill", description=bad_desc)})
            errors = validate_repo(root)
            self.assertTrue(any("XML/HTML tags" in e for e in errors), errors)

    def test_fail_missing_trigger_clauses_in_description(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = _make_valid_manifest(
                [
                    {
                        "id": "sample-skill",
                        "pack": "core",
                        "roles": ["pm"],
                        "status": "ready",
                        "summary": "Ready skill.",
                        "path": "skills/sample-skill/SKILL.md",
                    }
                ]
            )
            bad_desc = "Produces a generic deliverable without trigger clauses."
            _write_repo(root, manifest, {"sample-skill": _make_valid_skill_md("sample-skill", description=bad_desc)})
            errors = validate_repo(root)
            self.assertTrue(any("Use when" in e for e in errors), errors)
            self.assertTrue(any("Do not use when" in e for e in errors), errors)

    def test_fail_missing_next_skills_section(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = _make_valid_manifest(
                [
                    {
                        "id": "sample-skill",
                        "pack": "core",
                        "roles": ["pm"],
                        "status": "ready",
                        "summary": "Ready skill.",
                        "path": "skills/sample-skill/SKILL.md",
                    }
                ]
            )
            _write_repo(
                root,
                manifest,
                {"sample-skill": _make_valid_skill_md("sample-skill", include_next_skills=False)},
            )
            errors = validate_repo(root)
            self.assertTrue(any("## Next Skills" in e for e in errors), errors)

    def test_fail_skill_exceeds_250_lines(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = _make_valid_manifest(
                [
                    {
                        "id": "sample-skill",
                        "pack": "core",
                        "roles": ["pm"],
                        "status": "ready",
                        "summary": "Ready skill.",
                        "path": "skills/sample-skill/SKILL.md",
                    }
                ]
            )
            _write_repo(
                root,
                manifest,
                {"sample-skill": _make_valid_skill_md("sample-skill", extra_lines=230)},
            )
            errors = validate_repo(root)
            self.assertTrue(any("250-line" in e for e in errors), errors)

    def test_fail_missing_marketplace_json(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = _make_valid_manifest()
            _write_repo(root, manifest, include_marketplace=False)
            errors = validate_repo(root)
            self.assertTrue(any("marketplace.json" in e for e in errors), errors)

    def test_fail_marketplace_pack_mismatch(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = _make_valid_manifest()
            mp = _make_valid_marketplace(manifest)
            mp["plugins"][0]["skills"] = ["wrong-skill-id"]
            _write_repo(root, manifest, marketplace=mp)
            errors = validate_repo(root)
            self.assertTrue(any("does not match roles/manifest.json" in e for e in errors), errors)

    def test_fail_marketplace_duplicate_skill_id(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = _make_valid_manifest()
            mp = _make_valid_marketplace(manifest)
            mp["plugins"][0]["skills"] = ["stakeholder-discovery", "stakeholder-discovery"]
            _write_repo(root, manifest, marketplace=mp)
            errors = validate_repo(root)
            self.assertTrue(any("duplicate skill IDs" in e for e in errors), errors)

    def test_fail_marketplace_source_path_traversal(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = _make_valid_manifest()
            mp = _make_valid_marketplace(manifest)
            mp["plugins"][0]["source"] = "../outside/skills"
            _write_repo(root, manifest, marketplace=mp)
            errors = validate_repo(root)
            self.assertTrue(any("path traversal" in e for e in errors), errors)

    def test_fail_marketplace_source_remote_url(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = _make_valid_manifest()
            mp = _make_valid_marketplace(manifest)
            mp["plugins"][0]["source"] = "HTTPS://example.com/skills"
            _write_repo(root, manifest, marketplace=mp)
            errors = validate_repo(root)
            self.assertTrue(any("remote URL" in e for e in errors), errors)

    def test_fail_unregistered_skill_on_disk(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = _make_valid_manifest()
            _write_repo(root, manifest, {"rogue-skill": _make_valid_skill_md("rogue-skill")})
            errors = validate_repo(root)
            self.assertTrue(any("unregistered skill" in e for e in errors), errors)

    def test_fail_hygiene_leak_local_path(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = _make_valid_manifest()
            leaked_path = "C:\\" + "Users" + "\\alice\\secret-project"
            _write_repo(root, manifest, readme=f"# Toolkit\nLocal path: {leaked_path}\n")
            errors = validate_repo(root)
            self.assertTrue(any("windows-user-path" in e for e in errors), errors)

    def test_fail_hygiene_leak_token(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = _make_valid_manifest()
            fake_token = "gh" + "p_" + "A" * 20
            _write_repo(root, manifest, readme=f"# Toolkit\nToken: {fake_token}\n")
            errors = validate_repo(root)
            self.assertTrue(any("github-token" in e for e in errors), errors)


if __name__ == "__main__":
    unittest.main()
