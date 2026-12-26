# Adding a skill

## Is it a good fit?

- It is a folder with a `SKILL.md`, not an app or an MCP server.
- Its licence allows redistribution (MIT, Apache-2.0, BSD and similar). **No licence, "non-commercial" and "all rights reserved" can't be copied.** Such a skill can only be `linked`.
- It is useful to other people, and isn't already in `manifest.json`.
- You have read it and its scripts, and it does nothing hidden or harmful.

## Steps

1. **Pick an id (slug):** lowercase words joined by hyphens, unique in `manifest.json`.
2. **Copy the original folder** to `skills/<slug>/`, unchanged.
3. **Keep the licence.** If the folder has no licence file, copy the original repository's to `skills/<slug>/LICENSE`.
4. **Add `skills/<slug>/AISTACK_SOURCE.md`**, using the full 40-character commit you copied from:

   ```markdown
   # Source

   Copied by AiStack from **owner/repo** (`path/to/skill`) at commit `<commit>`.

   - Original: https://github.com/owner/repo/tree/<commit>/path/to/skill
   - Licence: see `LICENSE` in this folder (kept from the original)
   - Synced weekly from the original by AiStack.
   ```

5. **Add an entry to the end of `manifest.json`:**

   ```json
   {
    "slug": "my-skill",
    "title": "My Skill",
    "category": "development",
    "source": "community",
    "repo": "https://github.com/owner/repo",
    "path": "path/to/skill/SKILL.md",
    "name": "my-skill",
    "url": "https://github.com/owner/repo/tree/HEAD/path/to/skill",
    "hosted": false,
    "install": "npx skills add https://github.com/owner/repo --skill my-skill",
    "status": "copied",
    "upstream": "owner/repo",
    "commit": "<commit>",
    "subpath": "path/to/skill",
    "kind": "single",
    "dir": "skills/my-skill",
    "license_file": "LICENSE"
   }
   ```

6. **Credit the author** in the `CREDITS.md` table: add a row, or raise the count of an existing one.
7. **Check it:** `python3 scripts/validate.py my-skill`.

## Fields

| Field | Meaning |
|---|---|
| `slug` | Our id and folder name |
| `category` | One of the categories already used in the manifest |
| `name` | The `name` in the skill's own frontmatter, which can differ from the slug |
| `source` | `community` for skills from other repositories, `aistack` for our own |
| `upstream`, `subpath`, `commit` | Where the sync copies from (`owner/repo`, folder, full commit) |
| `kind` | `single`, or `pack` for a folder of several skills |
| `license_file` | The licence file's path in the original repository |
| `status` | `copied` or `linked` |
| `reason` | Linked skills only: why it isn't copied |

A linked skill has no folder here, so it leaves out `upstream`, `commit`, `subpath`, `kind`, `dir` and `license_file`, and adds `reason`.
