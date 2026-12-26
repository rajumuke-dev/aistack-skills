# Architecture

There is no server and no build step: the repository is the product.

## manifest.json

The source of truth: a JSON list with one entry per skill. An entry's `status` is:

- `copied`: the files are in `skills/<slug>/`;
- `linked`: only listed, with a `reason` (for example, a non-commercial licence). The installer can't install these.

A `copied` entry's `kind` is `single` (one `SKILL.md` at the top) or `pack` (several skills in subfolders). [Adding a skill](Adding-a-skill.md) describes every field.

## Weekly sync

`.github/workflows/sync.yml` runs `scripts/sync.py` every Monday and commits the result to `main`. For every copied skill it:

1. clones the original repository once, at its latest commit;
2. replaces `skills/<slug>/` with the current original, keeping our `LICENSE` and `AISTACK_SOURCE.md` when the original folder has none;
3. replaces the full copy in `upstream/`, if there is one;
4. records the new commit in the manifest and in `AISTACK_SOURCE.md`.

A skill whose original has disappeared stays as it was. Files over 95 MB are skipped, because GitHub rejects files over 100 MB. Linked files are copied as real files; linked folders, and links that leave the original repository, are skipped. Skills with `"upstream": "AiStack"` are written here and never synced.

## Checks

`scripts/validate.py` checks the manifest against the folders: unique ids, frontmatter, licence, source file and commit. `.github/workflows/ci.yml` runs it on every pull request, with the unit tests and ShellCheck.

## Installer

`install.sh` makes a shallow, sparse, blob-less clone in a temporary folder, so git downloads only the requested skill, then copies it to the target folder. A pack is installed as one folder per skill inside it.
