#!/usr/bin/env python3
"""Re-copy every skill in manifest.json from its original repository (run weekly by .github/workflows/sync.yml).

For each copied skill it fetches the original repo, replaces skills/<slug>/ with the current upstream folder
(keeping the licence and AISTACK_SOURCE.md), refreshes the full mirrors in upstream/, and records the new commit.
Skills whose upstream disappeared are left as they were."""
import json, re, shutil, subprocess, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAXB = 95 * 1024 * 1024

def inside(path, repo):
    """True if path, with symlinks followed, stays in the cloned repo and out of its .git folder."""
    try: rel = path.resolve().relative_to(repo.resolve())
    except (ValueError, OSError, RuntimeError): return False
    return ".git" not in rel.parts

def copy_tree(src, dst, repo):
    """Copy src (a folder in the clone at repo) to dst. Linked files are copied as real files; links that leave the
    clone, dangling links and linked folders (which can loop or duplicate a whole tree) are skipped."""
    def ignore(d, names):
        out = {".git"}
        for n in names:
            p = Path(d) / n
            if not inside(p, repo) or not p.exists() or (p.is_symlink() and p.is_dir()) or (p.is_file() and p.stat().st_size > MAXB):
                out.add(n)
        return out
    if dst.exists(): shutil.rmtree(dst)
    shutil.copytree(src, dst, ignore=ignore)

def main():
    man = json.loads((ROOT / "manifest.json").read_text())
    clones, changed = {}, 0
    with tempfile.TemporaryDirectory() as tmp:
        for e in man:
            if e.get("status") != "copied" or not e.get("upstream") or e["upstream"] == "AiStack": continue
            repo = e["upstream"]
            if repo not in clones:
                d = Path(tmp) / repo.replace("/", "__")
                r = subprocess.run(["git", "clone", "-q", "--depth", "1", f"https://github.com/{repo}.git", str(d)])
                clones[repo] = (d, subprocess.run(["git", "-C", str(d), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()) if r.returncode == 0 else None
                mirror = ROOT / "upstream" / repo.replace("/", "__")
                if clones[repo] and mirror.exists(): copy_tree(d, mirror, d)
            if not clones[repo]: continue
            d, sha = clones[repo]
            src = d / e["subpath"] if e.get("subpath") else d
            if not src.exists() or not inside(src, d) or sha == e.get("commit"): continue
            dst = ROOT / e["dir"]
            keep = {n: (dst / n).read_bytes() for n in ("LICENSE", "AISTACK_SOURCE.md") if (dst / n).exists() and not (src / n).exists()}
            copy_tree(src, dst, d)
            for n, b in keep.items(): (dst / n).write_bytes(b)
            (dst / "AISTACK_SOURCE.md").write_text(re.sub(r"commit `[0-9a-f]+`", f"commit `{sha}`", (dst / "AISTACK_SOURCE.md").read_text()).replace(e.get("commit") or "\0", sha))
            e["commit"] = sha; changed += 1

    (ROOT / "manifest.json").write_text(json.dumps(man, indent=1))
    print(f"updated {changed} skills")

if __name__ == "__main__":
    main()
