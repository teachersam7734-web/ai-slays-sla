"""Rebuild or verify the marketplace trees and downloads from the shared source."""

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "package"))
import build


def expected_files():
    resources = build.load_resources()
    files = {}
    for folder, platform in (("chatgpt", "openai"), ("claude-code", "claude-code")):
        for path, body in build.platform_tree(resources, platform).items():
            files[ROOT / "plugins" / folder / path] = body.encode("utf-8")
    for name, body in build.build().items():
        files[ROOT / "downloads" / name] = body
    return files


def validate_catalogs():
    targets = (
        (".claude-plugin/marketplace.json", "./plugins/claude-code",
         "plugins/claude-code/.claude-plugin/plugin.json"),
        (".agents/plugins/marketplace.json", "./plugins/chatgpt", "plugins/chatgpt/plugin.json"),
    )
    for path, expected_source, manifest in targets:
        catalog = json.loads((ROOT / path).read_text(encoding="utf-8"))
        plugin, = catalog["plugins"]
        source = plugin["source"]
        source = source if isinstance(source, str) else source["path"]
        identity = json.loads((ROOT / manifest).read_text(encoding="utf-8"))
        if source != expected_source or plugin["name"] != identity["name"]:
            raise SystemExit(f"Catalog source or plugin identity is wrong: {path}")
        if identity["version"] != build.VERSION:
            raise SystemExit(f"Version does not match the shared catalog: {manifest}")


def validate_homepage():
    contents = (ROOT / "README.md").read_text(encoding="utf-8")
    links = re.findall(r"\[[^\]\n]+\]\(([^ )]+)\)", contents)
    for path in links:
        if "://" in path or path.startswith("#"):
            continue
        if not (ROOT / path.split("#")[0]).is_file():
            raise SystemExit(f"README links to a missing file: {path}")
    preview = ROOT / "assets/social-preview.jpg"
    if not preview.is_file() or preview.stat().st_size >= 1_000_000:
        raise SystemExit("The share image must exist and be under 1 MB.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Compare without writing.")
    args = parser.parse_args()
    expected = expected_files()
    for path, body in expected.items():
        if args.check:
            if not path.is_file() or path.read_bytes() != body:
                raise SystemExit(f"Missing or out-of-date generated file: {path.relative_to(ROOT)}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(body)
    validate_catalogs()
    if args.check:
        validate_homepage()
        observed = {file for file in (ROOT / "plugins").rglob("*") if file.is_file()}
        stale = observed - expected.keys()
        if stale:
            names = ", ".join(sorted(file.relative_to(ROOT).as_posix() for file in stale))
            raise SystemExit(f"Stale files in generated plugin trees: {names}")
    print(f"Marketplace {build.VERSION} verified across {len(expected)} generated files.")


if __name__ == "__main__":
    main()
