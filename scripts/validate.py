#!/usr/bin/env python3
"""Check manifest.json and the skill folders. CI runs this on every pull request.

    python3 scripts/validate.py                    # everything
    python3 scripts/validate.py my-skill other     # only these skills (works in a sparse clone)

Standard library only. Prints every problem it finds and exits 1 if there are any."""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SLUG = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
COMMIT = re.compile(r"[0-9a-f]{40}")
LICENCE = re.compile(r"(licen[sc]e|copying)(\.\w+)?", re.I)
REQUIRED = ("slug", "title", "category", "source", "install", "status")

def frontmatter(text):
    """The top-level keys of a SKILL.md's YAML frontmatter, or None if it has no frontmatter."""
    m = re.match(r"\ufeff?---[ \t]*\r?\n(.*?)\r?\n---", text, re.S)
    return set(re.findall(r"^([\w-]+):", m[1], re.M)) if m else None

def check_entry(e, root):
    slug = e.get("slug") or "(no slug)"
    problems = [f"manifest entry has no {k!r}" for k in REQUIRED if not e.get(k)]
    if not SLUG.fullmatch(slug):
        problems.append("slug must be lowercase words joined by single hyphens")
        return problems
    if e.get("status") == "linked":
        problems += [f"linked skill has no {k!r}" for k in ("url", "reason") if not e.get(k)]
        return problems
    if e.get("status") != "copied":
        return problems + [f"unknown status {e.get('status')!r} (use 'copied' or 'linked')"]
    if e.get("dir") != f"skills/{slug}":
        problems.append(f"dir must be 'skills/{slug}'")
    folder = root / "skills" / slug
    if not folder.is_dir():
        return problems + [f"skills/{slug}/ does not exist"]
    skill = folder / "SKILL.md"
    if skill.is_file():
        keys = frontmatter(skill.read_text(encoding="utf-8", errors="replace"))
        if keys is None:
            problems.append("SKILL.md has no frontmatter")
        else:
            problems += [f"SKILL.md frontmatter has no {k!r}" for k in ("name", "description") if k not in keys]
    elif e.get("kind") != "pack":
        problems.append("no SKILL.md (a folder of several skills needs \"kind\": \"pack\")")
    elif not any(folder.rglob("SKILL.md")):
        problems.append("pack contains no SKILL.md")
    if e.get("upstream") != "AiStack":
        if not e.get("upstream"):
            problems.append("copied skill has no 'upstream' (owner/repo)")
        if not COMMIT.fullmatch(e.get("commit") or ""):
            problems.append("'commit' must be the full 40-character upstream commit")
        if not any(p.is_file() and LICENCE.fullmatch(p.name) for p in folder.iterdir()):
            problems.append("no LICENSE file in the skill folder")
        if not (folder / "AISTACK_SOURCE.md").is_file():
            problems.append("no AISTACK_SOURCE.md in the skill folder")
    return problems

def validate(root, only=()):
    """Every problem as 'slug: message'. With only, checks just those slugs."""
    try: entries = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
    except ValueError as err: return [f"manifest.json: not valid JSON ({err})"]
    slugs = [e.get("slug") for e in entries]
    out = [f"{s}: listed more than once in manifest.json" for s in sorted({s for s in slugs if s and slugs.count(s) > 1})]
    out += [f"{s}: not in manifest.json" for s in only if s not in slugs]
    for e in entries:
        if not only or e.get("slug") in only:
            out += [f"{e.get('slug')}: {p}" for p in check_entry(e, root)]
    if not only:
        listed = {e.get("slug") for e in entries if e.get("status") == "copied"}
        out += [f"{d.name}: folder exists but manifest.json does not list it as copied"
                for d in sorted((root / "skills").iterdir()) if d.is_dir() and d.name not in listed]
    return out

if __name__ == "__main__":
    found = validate(ROOT, sys.argv[1:])
    print("\n".join(found) if found else "All good.")
    sys.exit(1 if found else 0)
