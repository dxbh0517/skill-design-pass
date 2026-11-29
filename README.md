# design-pass

[![skills.sh](https://skills.sh/b/dxbh0517/skill-design-pass)](https://skills.sh/dxbh0517/skill-design-pass)

One entry point for making an existing page, component, or whole app look
and feel better. You say "design pass" or "make it less generic"; the agent
picks the right one or two design skills you have installed for the surface
(marketing page, product UI, motion, charts, mobile), audits with
before/after screenshots, implements inside your project's own components
and tokens, checks the layout at phone and desktop widths, and can finish
with a multi-model taste review.

Part of [dxbh-skills](https://github.com/dxbh0517/dxbh-skills) · browse all skills at <https://skills.dxbh.dev>.

## Install

Any one of these:

```sh
# 1. skills CLI
npx skills add dxbh0517/skill-design-pass

# 2. hub installer
git clone https://github.com/dxbh0517/dxbh-skills && ./dxbh-skills/install.sh design-pass

# 3. manual clone + symlink (pick your harness's skills dir)
git clone https://github.com/dxbh0517/skill-design-pass
ln -s "$PWD/skill-design-pass/skills/design-pass" ~/.claude/skills/design-pass
#   or ~/.agents/skills, ~/.cursor/skills, ~/.codex/skills
```

## Triggers

"design pass", "improve the design", "make it look less generic", "use the
taste skill", "apple design this", "polish the UI", "taste council", or
naming several design skills at once.

Not for: a pure layout bug like overflow on mobile (use `responsive-qa`),
checking that features work (`feature-audit`), or a single animation you can
ask a motion skill for directly.

## How it picks skills

[`skills/design-pass/references/routing.md`](skills/design-pass/references/routing.md)
maps each surface to a primary skill (with fallbacks) and one secondary. The
router reads that table and tells you what is installed:

```sh
python3 skills/design-pass/scripts/route.py "the landing page looks like AI slop"
# surface: Marketing / landing page (matched: landing, ai slop, slop)
# primary: design-taste-frontend: installed (~/.agents/skills)
#   alt high-end-visual-design: not installed -> npx skills add Leonxlnx/taste-skill@high-end-visual-design
# secondary: animate: installed (~/.agents/skills)
```

The routed skills are third-party and optional. If none for a surface is
installed, the agent shows the install command and carries on with your
project's own design system. Install commands for every routed skill are in
the Install table of `routing.md`.

## Requirements

- Python 3.8+ for `route.py` (stdlib only). Without it the agent reads the table itself.
- A browser for screenshots: T3 Code's preview tools, or Playwright (`npx playwright`).
- Optional dxbh skills: `responsive-qa` (layout checks), `council` (multi-model
  taste review; without it you get a single-model critique, labelled as such),
  `feature-audit` (page inventory for whole-app passes).

Works in Claude Code, Codex, Cursor and T3 Code.

## Privacy

Screenshots of your app are saved to the harness scratchpad (or
`${TMPDIR:-/tmp}/design-pass/`), not your repo. When a taste council runs,
those screenshots and the changed file paths are shared with the models in
the council. `route.py` only lists skill folders on disk; it makes no network calls.

## Development

```sh
python3 tools/check_skill.py
python3 -m unittest discover -s tests -v
```

## License

MIT
