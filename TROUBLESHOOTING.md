# Troubleshooting

This guide covers common problems when installing or using the AiStack skills in this repository.

## A skill does not appear in my agent

Check that the skill folder was copied to the location your agent expects, that the folder name matches the skills folder exactly and that you restarted the agent session after installing. Compare your setup with the README and install.sh.

## The install script fails

Run the script from a clean checkout, read the first error message carefully and check file permissions and shell compatibility. If a download or sync step fails, retry once and note the exact command and error output.

## A skill looks out of date

Skills are synced from their originals. Check manifest.json, CREDITS.md and the upstream folder for source and credit information, and check CHANGELOG.md for recent sync notes before editing a copied skill by hand.

## License or credit questions

Each copied skill keeps its license and credits. Check the skill folder first, then CREDITS.md and the root LICENSE file. If credit information looks wrong, open an issue with the skill name and the source link.

## A skill triggers at the wrong time

Review the skill description and your agent instructions for overlapping trigger wording. Test with a prompt that clearly matches one skill, then narrow the wording if another skill is being selected.

## Still stuck?

Search existing GitHub issues first. If you open a new issue, include your agent and version, operating system, skill name, install method, expected behaviour, actual behaviour and error output with secrets removed.
