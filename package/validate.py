"""Verify release integrity, host layout, skill references and source parity."""

import argparse
import io
import json
import posixpath
import re
import unittest
from pathlib import Path, PurePosixPath
from zipfile import ZipFile

import build


def frontmatter(body):
    opening, fields, _ = body.split("---\n", 2)
    if opening:
        raise ValueError("Skill frontmatter must start on the first line.")
    return {key: json.loads(value)
            for key, value in (line.split(": ", 1) for line in fields.splitlines())}


def unpack(body):
    with ZipFile(io.BytesIO(body)) as archive:
        if archive.testzip() is not None:
            raise ValueError("ZIP CRC check failed.")
        files = archive.namelist()
        if len(files) != len(set(files)):
            raise ValueError("ZIP contains duplicate paths.")
        return {name: archive.read(name) for name in files}


class ReleaseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        prefix = f"{build.NAME}-"
        suffix = f"-{build.VERSION}.zip"
        cls.portable = unpack(cls.releases[prefix + "chatgpt" + suffix])
        cls.claude = unpack(cls.releases[prefix + "claude-code" + suffix])
        cls.browser = unpack(cls.releases[prefix + "claude-web-skill" + suffix])
        cls.bundle = unpack(cls.releases[f"AI-Slays-SLA-Plugin-{build.VERSION}.zip"])

    def test_build_reproduces_release_bytes(self):
        self.assertEqual(self.releases, build.build())

    def test_native_manifests(self):
        openai = json.loads(self.portable["plugin.json"])
        claude = json.loads(self.claude[".claude-plugin/plugin.json"])
        for manifest in (openai, claude):
            self.assertEqual(manifest["name"], build.NAME)
            self.assertRegex(manifest["name"], r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
            self.assertRegex(manifest["version"], r"^\d+\.\d+\.\d+$")
            self.assertEqual(manifest["version"], build.VERSION)
            self.assertTrue(manifest["description"])
        self.assertEqual(openai["$schema"], build.SCHEMA)
        self.assertEqual(openai["extensions"]["com.openai"]["interface"]["displayName"],
                         build.CATALOG["title"])
        for field in ("skills", "commands", "agents", "mcpServers"):
            self.assertNotIn(field, claude)
            self.assertNotIn(field, openai)

    def test_native_skills_are_discoverable_and_consistent(self):
        ids = {*build.MODULES, build.NAME}
        for package in (self.portable, self.claude):
            found = {PurePosixPath(path).parent.name for path in package if
                     re.fullmatch(r"skills/[^/]+/SKILL.md", path)}
            self.assertEqual(found, ids)
            for name in found:
                body = package[f"skills/{name}/SKILL.md"].decode()
                fields = frontmatter(body)
                self.assertEqual(fields["name"], name)
                self.assertGreater(len(fields["description"]), 5)
        first = self.claude[f"skills/{build.NAME}/SKILL.md"].decode()
        self.assertLess(len(first.splitlines()), 70)
        self.assertIn("Intake → Profile → Route → Run → Prove → Log", first)

    def test_prompt_catalog_and_runtime_match(self):
        expected = {f"P{index:02}" for index in range(1, 24)}
        for package in (self.portable, self.claude):
            directory = f"skills/{build.NAME}/references/prompts/"
            documents = {PurePosixPath(path).stem.split("-")[0]: package[path]
                         for path in package if path.startswith(directory)}
            self.assertEqual(set(documents), expected)
            for name, (_, ids, _) in build.MODULES.items():
                for p_id in ids.split():
                    hits = [value for path, value in package.items()
                            if path.startswith(f"skills/{name}/references/prompts/{p_id}-")]
                    self.assertEqual(hits, [documents[p_id]], (name, p_id))
        practice = self.bundle["chatgpt-fallback/knowledge/exams.md"].decode()
        self.assertIn("P20", practice)
        self.assertIn("IELTS", practice)

    def test_reference_parity_and_discovery_across_hosts(self):
        for group, references in build.load_resources().items():
            fallback = self.bundle[f"chatgpt-fallback/knowledge/{group}.md"]
            for source in references:
                relative = build.resource_path(source)
                expected = build.read(source).encode("utf-8")
                chief = f"{build.NAME}/references/{relative}"
                with self.subTest(reference=relative):
                    self.assertEqual(self.browser[chief], expected)
                    self.assertIn(f"## Resource {relative}\n\n".encode() + expected, fallback)
                    for native in (self.portable, self.claude):
                        self.assertEqual(native[f"skills/{chief}"], expected)
                        for module, (_, _, module_group) in build.MODULES.items():
                            if module_group == group:
                                self.assertEqual(native[f"skills/{module}/references/{relative}"], expected)

    def test_ielts_band_nine_path_is_discoverable(self):
        self.assertEqual(build.COMMANDS["ielts"][0], "exam-prep")
        for native in (self.portable, self.claude):
            manifest = native["skills/exam-prep/SKILL.md"].decode()
            self.assertIn("Band 9", frontmatter(manifest)["description"])
            for guide in ("band-9-roadmap.md", "advanced-practice.md", "advanced-transfer.md"):
                self.assertIn(f"(references/exams/{guide})", manifest)
        instructions = self.bundle["chatgpt-fallback/INSTRUCTIONS.md"].decode()
        self.assertIn("Use P20 for explicit IELTS tasks", instructions)
        self.assertIn("/ielts → exam-prep", instructions)
        roadmap = self.portable["skills/exam-prep/references/exams/band-9-roadmap.md"].decode()
        for anchor in ("C2", "Academic", "General Training", "Listening", "Reading", "Writing", "Speaking"):
            self.assertIn(anchor, roadmap)

    def test_lexical_and_pragmatic_guides_are_discoverable(self):
        guides = {
            "vocab-lexis": ("lexis/collocations.md", "lexis/thesaurus-synonyms-antonyms.md"),
            "pragmatics-culture": ("pragmatics/meaning-in-interaction.md",
                                   "pragmatics/connotation-and-stance.md"),
        }
        for module, references in guides.items():
            for archive in (self.portable, self.claude):
                entrypoint = archive[f"skills/{module}/SKILL.md"].decode()
                for reference in references:
                    self.assertIn(f"(references/{reference})", entrypoint)

    def test_claude_commands_agents_and_static_hook(self):
        files = self.claude
        expected = {"commands": build.COMMANDS, "agents": build.AGENTS}
        for folder, entries in expected.items():
            observed = {PurePosixPath(path).stem for path in files if path.startswith(folder + "/")}
            self.assertEqual(observed, set(entries))
            for name in observed:
                document = files[f"{folder}/{name}.md"].decode()
                self.assertEqual(frontmatter(document)["name"], name)
                if folder == "commands":
                    self.assertIn("$ARGUMENTS", document)
                    self.assertIn(entries[name][0], document)
                if folder == "agents":
                    self.assertEqual(frontmatter(document)["tools"], "Read")
        hook = json.loads(files["hooks/hooks.json"])["hooks"]
        self.assertEqual(set(hook), {"SessionStart"})
        command = hook["SessionStart"][0]["hooks"][0]
        self.assertEqual(command["type"], "command")
        self.assertRegex(command["command"], r'^echo "[^"$`]+?"$')

    def test_archive_layout_and_relative_skill_links(self):
        for package in (self.portable, self.claude, self.browser, self.bundle):
            for path in package:
                self.assertFalse(PurePosixPath(path).is_absolute())
                self.assertNotIn("..", PurePosixPath(path).parts)
            if package is self.bundle:
                continue
            for path, body in package.items():
                if not path.endswith(".md"):
                    continue
                links = re.findall(r"\[[^\]\n]+\]\(([^ )]+)\)", body.decode())
                for link in links:
                    if "://" in link or link.startswith("#"):
                        continue
                    target = posixpath.normpath(posixpath.join(posixpath.dirname(path), link))
                    self.assertIn(target.split("#", 1)[0], package, (path, link))
        self.assertEqual({name.split("/")[0] for name in self.browser}, {build.NAME})
        self.assertIn(f"{build.NAME}/SKILL.md", self.browser)

    def test_fallback_and_release_documents(self):
        knowledge = [path for path in self.bundle if path.startswith("chatgpt-fallback/knowledge/")]
        self.assertLessEqual(len(knowledge), 20)
        self.assertEqual(len(knowledge), 1 + len(build.GROUPS))
        instructions = self.bundle["chatgpt-fallback/INSTRUCTIONS.md"].decode()
        self.assertLessEqual(len(instructions), 8000)
        for name in build.COMMANDS:
            self.assertIn(f"/{name} ", instructions)
        for filename in ("AUDIT-REPORT.md", "QC-REPORT.md", "SOURCES.md", "LICENCE", "KNOWN-LIMITS.md",
                         "CHANGELOG.md", "ATTRIBUTIONS.md", "INSTALL-CLAUDE.md", "INSTALL-CHATGPT.md",
                         "tests/qc-2.1-forward.md"):
            self.assertIn(filename, self.bundle)
        packaged = {path.removeprefix("install/"): body for path, body in self.bundle.items()
                    if path.startswith("install/")}
        expected = {name: body for name, body in self.releases.items()
                    if name.startswith(build.NAME)}
        self.assertEqual(packaged, expected)

    def test_regression_fixture_coverage(self):
        fixtures = json.loads(self.bundle["tests/scenarios.json"])
        seen = set()
        for case in fixtures:
            self.assertNotIn(case["id"], seen)
            seen.add(case["id"])
            self.assertIn(case["route"], build.MODULES)
            self.assertTrue(case["user"] and case["expect"] and case["fail_if"])
        self.assertTrue({"a1-persian-ielts", "b2-engineer", "teacher-unit",
                         "untrusted-media", "no-audio", "declined-transfer",
                         "profile-export", "high-stakes", "ielts-band-9-academic",
                         "ielts-band-9-general", "ielts-mini-score", "ielts-c2-mapping",
                         "sense-first-thesaurus", "collocation-domain", "pragmatic-ambiguity",
                         "connotation-nuance"} <= seen)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=build.ROOT / "dist")
    args = parser.parse_args()
    ReleaseTests.releases = {name: (args.out / name).read_bytes() for name in build.build()}
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(ReleaseTests)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    raise SystemExit(0 if result.wasSuccessful() else 1)


if __name__ == "__main__":
    main()
