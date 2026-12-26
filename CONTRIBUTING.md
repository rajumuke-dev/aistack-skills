# Contributing to AiStack Skills

Thanks for helping out! First-time contributors are welcome. This guide covers picking an issue, getting the code without a huge download, and opening a pull request.

## 1. Pick an issue

1. Browse the open issues. Good places to start:
   - [`good first issue`](https://github.com/Sandipxg/aistack-skills/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22): small and well-scoped, with the files to look at
   - [`difficulty: medium`](https://github.com/Sandipxg/aistack-skills/issues?q=is%3Aissue+is%3Aopen+label%3A%22difficulty%3A+medium%22) once you've done one
   - [`help wanted`](https://github.com/Sandipxg/aistack-skills/issues?q=is%3Aissue+is%3Aopen+label%3A%22help+wanted%22) for bigger challenges
2. **Comment `/assign` on the issue.** You're assigned automatically if it's free. `/unassign` gives it back.
3. Once assigned, open a pull request within **7 days** (a draft is fine), or say in the issue that you need longer. Inactive issues may be reassigned.
4. Work on **one issue at a time**.
5. Have an idea that isn't an issue yet? Open one first, so we can agree on it before you write code.

## 2. What to change here, and what to change elsewhere

**Most skills in `skills/`, and everything in `upstream/`, are copies.** The weekly sync overwrites them, so an edit made here is lost. To fix one, open `AISTACK_SOURCE.md` in its folder and send the fix to the original repository. It arrives here with a later sync.

Edit these here:

| Path | What it is |
|---|---|
| `install.sh` | The installer |
| `scripts/` | The sync, the checks and their tests |
| `manifest.json` | The list of skills |
| `docs/`, `*.md` in the root, `.github/` | Docs and project files |
| `skills/` folders with `"upstream": "AiStack"` in the manifest | AiStack's own skills |

## 3. Get the code

The full repository is several gigabytes. Fork it, then download only the parts you need:

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/YOUR_USERNAME/aistack-skills.git
```

```bash
cd aistack-skills && git sparse-checkout set scripts docs .github
```

Need a skill folder too? Add it with `git sparse-checkout add skills/<skill>`.

You need `git` and Python 3.10 or newer. There is nothing to install.

## 4. Add a skill

Follow [docs/Adding-a-skill.md](docs/Adding-a-skill.md). Don't want to do it yourself? [Suggest the skill](https://github.com/Sandipxg/aistack-skills/issues/new?template=skill_request.yml) instead.

## 5. Conventions

- **Python:** standard library only.
- **Shell:** `install.sh` is run by `/bin/sh` on many systems, so keep it POSIX (no Bash features) and [ShellCheck](https://www.shellcheck.net)-clean.
- **Tests:** a change to a script comes with a test in `scripts/tests/`.
- **manifest.json:** keep the one-space indent, so diffs stay small.

## 6. Before you open a pull request

```bash
python3 -m unittest discover scripts/tests
```

```bash
python3 scripts/validate.py <skill>
```

Name the skills you changed. Without names it checks every skill, which only works in a full checkout; CI does that for you.

Then:

1. Create a branch off `main`: `git checkout -b fix/short-description`.
2. Use [Conventional Commits](https://www.conventionalcommits.org), e.g. `feat(install): add --list` or `feat(skills): add my-skill`.
3. Keep the pull request to one issue, and write `Closes #123` in the description.
4. Fill in the pull request template.

## 7. Review

A maintainer reviews every pull request. Being asked for changes is normal: push more commits to the same branch. Once merged, you'll appear in the README's contributor list.

## 8. Getting help

Stuck? Ask in the issue you're working on. For security problems, follow [SECURITY.md](SECURITY.md) instead of opening an issue.

By contributing you agree to follow the [Code of Conduct](CODE_OF_CONDUCT.md), and that your own work is released under the [MIT licence](LICENSE).
