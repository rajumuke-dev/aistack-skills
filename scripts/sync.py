#!/usr/bin/env python3
"""Re-copy every skill in manifest.json from its original repository (run weekly by .github/workflows/sync.yml).

For each copied skill it fetches the original repo, replaces skills/<slug>/ with the current upstream folder
(keeping the licence and AISTACK_SOURCE.md), refreshes the full mirrors in upstream/, and records the new commit.
Skills whose upstream disappeared are left as they were."""
import json, re, shutil, subprocess, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAXB = 95 * 1024 * 1024
man = json.loads((ROOT / "manifest.json").read_text())

def copy_tree(src, dst):
    def ignore(d, names):
        out = {".git"}
        for n in names:
            p = Path(d) / n
            if (p.is_symlink() and not p.exists()) or (p.is_file() and p.stat().st_size > MAXB):
                out.add(n)
        return out
    if dst.exists(): shutil.rmtree(dst)
    shutil.copytree(src, dst, ignore=ignore, ignore_dangling_symlinks=True)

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
            if clones[repo] and mirror.exists(): copy_tree(d, mirror)
        if not clones[repo]: continue
        d, sha = clones[repo]
        src = d / e["subpath"] if e.get("subpath") else d
        if not src.exists() or sha == e.get("commit"): continue
        dst = ROOT / e["dir"]
        keep = {n: (dst / n).read_bytes() for n in ("LICENSE", "AISTACK_SOURCE.md") if (dst / n).exists() and not (src / n).exists()}
        copy_tree(src, dst)
        for n, b in keep.items(): (dst / n).write_bytes(b)
        (dst / "AISTACK_SOURCE.md").write_text(re.sub(r"commit `[0-9a-f]+`", f"commit `{sha}`", (dst / "AISTACK_SOURCE.md").read_text()).replace(e.get("commit") or "\0", sha))
        e["commit"] = sha; changed += 1

(ROOT / "manifest.json").write_text(json.dumps(man, indent=1))
print(f"updated {changed} skills")
