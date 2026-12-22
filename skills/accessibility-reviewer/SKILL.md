---
name: accessibility-reviewer
description: Review and fix accessibility in React/HTML UI against WCAG 2.2 AA. Use when the user asks for an a11y audit, mentions screen readers, keyboard navigation, contrast or ARIA, or before releasing a new component.
---

# Accessibility Reviewer

## Check, in this order
1. **Keyboard**: Tab through everything. Order matches reading order, focus is always visible, no traps, Escape closes overlays.
2. **Semantics**: native elements first (`button`, `a`, `label`, `dialog`). One `h1`, headings in order, landmarks present.
3. **Names**: every control has an accessible name; icon-only buttons have `aria-label`.
4. **Live updates**: async results, toasts and streaming text announce through `aria-live` or `role="status"`.
5. **Contrast**: 4.5:1 for text, 3:1 for large text and UI parts, in both themes.
6. **Motion**: animations stop or simplify under `prefers-reduced-motion`.

## Report
List findings as `file:line — issue — fix`, highest impact first. Fix the ones that need no design decision; ask about the rest.
