# Design skill routing

Pick one **primary** for the surface and at most one **secondary** for a
specific gap. Names refer to skills you may have installed from other
collections. In the Primary column, `→` means "if missing, use the next".

This file is the single source of truth: `scripts/route.py` parses the
routing table and the install table below. Keep their shape: one row per
surface, skill names in backticks, keywords comma-separated.

Keywords come in two kinds. A plain keyword is a **surface** word: what is
being designed (dashboard, form, landing page, chart, sheet, transition).
A keyword prefixed with `~` is a **taste** word: how it should feel or what
is wrong with it (generic, slop, polish, cleaner, premium). A row's score is
its surface hits first, taste hits only break ties, and an earlier row wins
a remaining tie. So "make the dashboard look less generic" routes to Product
UI (dashboard), while "looks generic" alone still routes to Marketing.

## Routing table

| Surface | Keywords | Primary | Good secondary |
| --- | --- | --- | --- |
| Marketing / landing page | landing, marketing, hero, homepage, home page, ~generic, ~ai slop, ~slop, ~taste, portfolio, ~premium, ~expensive, ~lackluster | `design-taste-frontend` → `high-end-visual-design` → `impeccable` | `animate` (one hero moment) |
| Redesign of an existing site | redesign, revamp, refresh, modernize, overhaul, upgrade the site | `redesign-existing-projects` → `impeccable` | `design-taste-frontend` |
| Product UI | dashboard, settings, form, forms, list, table view, modal, admin, app ui, product ui, ~cluttered, ~cleaner, sidebar | `impeccable` → `ui-ux-pro-max` | `emil-design-eng` (polish) |
| Apple-like, native feel | apple, ios, native feel, sheet, sheets, gesture, gestures, spring, springs, materials, glass | `apple-design` | `emil-design-eng` |
| Small-detail polish | ~polish, button, buttons, input, inputs, toast, toasts, empty state, empty states, ~micro, ~details | `emil-design-eng` | `impeccable` |
| Motion: new | animate, animation, add motion, transition, transitions, page transition, scroll story, hover effect | `animate` | `apple-design` |
| Motion: critique | lackluster animation, animation for the sake of it, review animation, review the animation, janky, too much motion | `review-animations` | `animate` |
| Motion: whole codebase | improve animations, all animations, animations across, every animation, motion audit | `improve-animations` | `review-animations` |
| Charts, KPIs, numbers | chart, charts, graph, kpi, kpis, metrics, numbers, data viz, dataviz, visualization, stat tile | `dataviz` → `ui-ux-pro-max` | `impeccable` |
| Mobile app (React Native / Expo) | react native, expo, expo app, reanimated, mobile app, native app | `animate-expo` | `apple-design` |
| Minimalist style | minimalist, minimal, editorial, monochrome, bento, calm | `minimalist-ui` | `impeccable` |
| Brutalist style | brutalist, brutalism, industrial, terminal, swiss, raw | `industrial-brutalist-ui` | `impeccable` |
| Google Stitch / DESIGN.md | stitch, google stitch, design.md, design system file | `stitch-design-taste` | `impeccable` |
| Layout bug, not taste | overflow, overflows, overflowing, cut off, clipped, not fully visible, horizontal scroll, broken on mobile | `responsive-qa` | — |

## Signals in the request

- Names a skill → use it; route only the remaining gap.
- "Taste", "taste skill" → `design-taste-frontend`.
- "Lackluster animation", "animation for the sake of it" → `review-animations`
  first; remove before adding.
- "Overflowing", "not fully visible", "cut off on mobile" → this is a bug,
  not taste: run `responsive-qa` first, then design.

## Conflicts

When two skills disagree (for example dense dashboard vs. generous
whitespace), the primary wins for its surface, and the project's existing
design system beats both.

## Install

Sources confirmed from the `npx skills` lock file and the skills.sh registry
(2026-11-28). A skill marked "source unknown" has no confirmed public
source; skip it and use the next one in its row.

| Skill | Install |
| --- | --- |
| `design-taste-frontend` | `npx skills add Leonxlnx/taste-skill@design-taste-frontend` |
| `high-end-visual-design` | `npx skills add Leonxlnx/taste-skill@high-end-visual-design` |
| `redesign-existing-projects` | `npx skills add Leonxlnx/taste-skill@redesign-existing-projects` |
| `minimalist-ui` | `npx skills add Leonxlnx/taste-skill@minimalist-ui` |
| `industrial-brutalist-ui` | `npx skills add Leonxlnx/taste-skill@industrial-brutalist-ui` |
| `stitch-design-taste` | `npx skills add Leonxlnx/taste-skill@stitch-design-taste` |
| `impeccable` | `npx skills add pbakaus/impeccable@impeccable` |
| `ui-ux-pro-max` | `npx skills add nextlevelbuilder/ui-ux-pro-max-skill@ui-ux-pro-max` |
| `emil-design-eng` | `npx skills add emilkowalski/skills@emil-design-eng` |
| `apple-design` | `npx skills add emilkowalski/skills@apple-design` |
| `animate` | `npx skills add emilkowalski/skills@animate` |
| `review-animations` | `npx skills add emilkowalski/skills@review-animations` |
| `improve-animations` | `npx skills add emilkowalski/skills@improve-animations` |
| `animate-expo` | `npx skills add emilkowalski/skills@animate-expo` |
| `responsive-qa` | `npx skills add dxbh0517/skill-responsive-qa` |
| `dataviz` | source unknown |
