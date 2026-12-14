#!/usr/bin/env python3
"""Unit tests for scripts/validate_skills.py using Python 3 stdlib only."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from validate_skills import validate_repo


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
        "schema_version": "1.0.0",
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


def _make_valid_skill_md(
    name: str = "sample-skill",
    description: str = "Concise plain-text summary of the skill.",
    license_name: str = "MIT",
    pack: str = "core",
) -> str:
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
"""


def _write_repo(root: Path, manifest: dict, skill_files: dict[str, str] | None = None, readme: str = "# Toolkit\n") -> None:
    (root / "roles").mkdir(parents=True, exist_ok=True)
    (root / "skills").mkdir(parents=True, exist_ok=True)
    (root / "templates").mkdir(parents=True, exist_ok=True)
    (root / "scripts").mkdir(parents=True, exist_ok=True)
    (root / "README.md").write_text(readme, encoding="utf-8")
    (root / "roles" / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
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
            bad_desc = "Contains <script>alert(1)</script> tag."
            _write_repo(root, manifest, {"sample-skill": _make_valid_skill_md("sample-skill", description=bad_desc)})
            errors = validate_repo(root)
            self.assertTrue(any("XML/HTML tags" in e for e in errors), errors)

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
