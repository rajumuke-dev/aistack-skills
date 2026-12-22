---
name: ui-polish-pass
description: Make an existing screen or component feel finished. Use when the user says "polish", "make it feel better", "clean up the UI", or before shipping a new screen.
---

# UI Polish Pass

Go through every section below for the target screen. Fix issues as you go, then report a short list of what changed.

## States
- [ ] Empty, loading, error and long-content states exist and look intentional.
- [ ] Buttons show pending state and cannot be double-submitted.

## Layout
- [ ] Spacing uses the project's scale only; no one-off pixel values.
- [ ] Text never touches container edges on a 320px-wide screen.
- [ ] Alignment: every column of content shares a left edge.

## Type & colour
- [ ] At most 3 font sizes per card; headings use the type scale.
- [ ] Contrast passes AA in light and dark mode.

## Motion
- [ ] Transitions are 150–250ms, ease-out for entering, ease-in for leaving.
- [ ] Everything respects prefers-reduced-motion.

## Interaction
- [ ] Visible focus ring on every interactive element.
- [ ] Hover, active and disabled styles on every button.
- [ ] Click targets are at least 40×40px on touch.

## Copy
- [ ] Buttons say what they do ("Save changes", not "Submit").
- [ ] Error messages say what happened and what to do next.
