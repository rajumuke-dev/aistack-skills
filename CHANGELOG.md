# Changelog

Notable changes to this repository's own files. Weekly skill syncs are not listed; see the commit history.

## [Unreleased]

### Added
- Contributing guide, code of conduct, security policy, MIT licence for the repository's own files, issue forms and a pull request template.
- `scripts/validate.py`, which checks the manifest and every skill folder, with unit tests and CI.
- `/assign` and `/unassign` comments on issues.
- Docs: architecture, adding a skill, and roadmap.

### Fixed
- The sync dropped files that were relative symlinks in the original repository. They are now copied as real files.

### Security
- The sync no longer follows symlinks that point outside the original repository.
