# AiStack Skills

Every skill listed on [AiStack](https://aistack-eight.vercel.app/skills) in one repository: **1014 skills**, copied from
their original open-source repositories with their licences kept, and synced weekly from the originals.

## Install a skill

```sh
curl -fsSL https://raw.githubusercontent.com/Sandipxg/aistack-skills/main/install.sh | sh -s <skill>
```

`<skill>` is the skill's AiStack id (the last part of its page URL, e.g. `brag-launch-video`). This downloads only
that skill's folder into `.claude/skills/` (pass a second argument for another folder). Skill packs install every
skill they contain. Requires `git`.

## Layout

- `skills/<skill>/` — the skill exactly as its authors published it, plus `LICENSE` and `AISTACK_SOURCE.md`
  (original repo, path and commit).
- `upstream/<owner>__<repo>/` — full copies of the original repositories for video, 3D and sound skills
  (examples, samples, docs, kits), so nothing is lost.
- `manifest.json` — every AiStack skill with its source, commit and licence status.
- `CREDITS.md` — original authors and licences.
- `scripts/sync.py` + `.github/workflows/sync.yml` — the weekly sync.

A few skills are not copied (non-commercial or missing licences, or apps rather than skills); AiStack links to their
originals instead. See `CREDITS.md`.
