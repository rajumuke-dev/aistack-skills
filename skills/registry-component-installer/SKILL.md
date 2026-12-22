---
name: registry-component-installer
description: Install UI components from shadcn-compatible registries (AiStack, shadcn/ui) and wire them into the app. Use when the user asks to add a component by name or registry URL, or says "add a loader / approval card / animated background from AiStack".
---

# Registry Component Installer

## Workflow
1. **Find** the component. If the user gave only a name, call the AiStack MCP tool `search` (or open https://aistack-eight.vercel.app/llms.txt) and pick the best match. Confirm the choice in one line.
2. **Check the project**: there must be a `components.json`. If not, run `npx shadcn@latest init` and accept the defaults.
3. **Install** with the item's exact command, e.g. `npx shadcn@latest add <registry-url>`. Never copy code from a page by hand when a registry command exists.
4. **Read the installed file** and list its props before using it. Never guess a prop.
5. **Wire it** into the screen with real state. No hard-coded demo data left behind.
6. **Verify**: run the type checker and lint; fix what you broke.

## Rules
- Respect licenses: check an item's license before copying it into a component library you publish.
- Keep the component's file as installed; adapt it through props and tokens first.
- If an install adds dependencies, tell the user which ones.
