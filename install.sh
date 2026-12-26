#!/bin/sh
# Install one AiStack skill (or skill pack) into your project.
#   curl -fsSL https://raw.githubusercontent.com/Sandipxg/aistack-skills/main/install.sh | sh -s <skill> [target-dir]
# Downloads only that skill's folder, not the whole repository. Default target: .claude/skills
set -e
usage() {
  echo "usage: ... | sh -s <skill> [target-dir]   (find skills at https://aistack-eight.vercel.app/skills)"
  echo "  target-dir defaults to .claude/skills"
  echo "  example: curl -fsSL https://raw.githubusercontent.com/Sandipxg/aistack-skills/main/install.sh | sh -s <skill> .claude/skills"
}
case "$1" in -h|--help) usage; exit 0 ;; esac
slug="$1"; target="${2:-.claude/skills}"
[ -n "$slug" ] || { usage; exit 1; }
command -v git >/dev/null 2>&1 || { echo "git is required"; exit 1; }
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
git clone -q --depth 1 --filter=blob:none --sparse https://github.com/Sandipxg/aistack-skills "$tmp"
git -C "$tmp" sparse-checkout set "skills/$slug"
src="$tmp/skills/$slug"
[ -d "$src" ] || { echo "No skill named '$slug'. Browse https://aistack-eight.vercel.app/skills"; exit 1; }
mkdir -p "$target"
if [ -f "$src/SKILL.md" ]; then
  rm -rf "${target:?}/$slug"; cp -R "$src" "$target/$slug"
  echo "Installed $slug -> $target/$slug"
else
  # A pack: install each skill inside it as its own folder.
  find "$src" -name SKILL.md -not -path '*/node_modules/*' -not -path '*/.agents/*' | while read -r f; do
    d=$(dirname "$f"); n=$(basename "$d")
    rm -rf "${target:?}/$n"; cp -R "$d" "$target/$n"; echo "Installed $n -> $target/$n"
  done
fi
