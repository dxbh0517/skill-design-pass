# Changelog

All notable changes to this skill are documented here. Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/); versions follow [SemVer](https://semver.org/).

## [1.0.0] - 2026-11-28

### Added
- Standalone repo layout (`skills/design-pass/`), `skill.json`, trigger evals, CI and the vendored validator.
- `scripts/route.py`: picks primary and secondary skills from `references/routing.md` and reports which are installed, with tests.
- Install table in `references/routing.md` with confirmed `npx skills add` sources for every routed skill.
- Harness fallbacks: Playwright for screenshots, single-model critique when `council` is not installed, an inline responsive check when `responsive-qa` is not installed.

### Changed
- When no routed skill is installed, show the install command and continue with the project's own design system instead of stalling.
- Before/after screenshots go to the scratchpad (or `${TMPDIR:-/tmp}/design-pass/…`), not the repo.
