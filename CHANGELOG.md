# Changelog

All notable changes to this project are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/); this project aims to follow
[Semantic Versioning](https://semver.org/).

## [Unreleased]

## [0.1.0] - 2026-10-03

Initial release.

### Added

- `install.sh` installs the kit project-locally and offline, never overwriting an existing file; an
  existing directory such as `docs/adr/` still receives the files it is missing. `SKILLS_DIR`
  points the skills at an external location.
- `install.sh --dry-run` reports every action without touching the target, including one that does
  not exist yet.
- `install.sh --upgrade` replaces kit files the adopter never edited, three-way merges the edited
  ones, and writes `<file>.sdlc-conflict` beside a file when both sides changed the same lines.
  Filled templates and pinned snapshots are never merged.
- `install.sh --upgrade --adopt FILE` marks a path adopter-owned: the kit never writes, merges, or
  re-adds it.
- `install.sh --upgrade --resolved FILE` keeps a hand-merged file, re-anchors it on the current kit
  version, ends any adoption, and removes its conflict file, so later upgrades merge instead of
  conflicting again.
- Skills: `bootstrap` sets a project up once; `code-review` and `security-review` review a change
  before its pull request; `address-review` works through review comments and settles each one with
  evidence; `grilling` stress-tests a plan; `unslop` keeps human-facing prose plain. A
  `frontend-design` snapshot ships unchanged, pinned per file in `vendor/skills.lock.json`.
- `required-skills.yml` records where `AGENTS.md` calls each skill, so a runtime that cannot invoke
  skills still runs the workflow from `AGENTS.md` alone.
- `templates/AGENTS.md` carries the rules, the two gates, the review order, and where things live,
  within its line budget; `templates/CLAUDE.md` is a one-line pointer to it.
- Project documents: `architecture.md`, `context.md`, `threat-model.md` with its trust-boundary
  table, `test-strategy.md` with a Local run command, `specs/` for current behavior, `changes/` for
  proposals, and an ADR template.
- GitHub templates: a pull request template with a criterion-to-test proof table, and a stack-neutral
  CI workflow that fails until the project sets its check command.
- `scripts/validate-kit.sh` checks the manifest and templates, the installer's no-clobber,
  containment, umask, interruption-recovery, and dry-run guarantees, the vendor pins, and the
  operative rules in `templates/AGENTS.md`; `validate-required-skills.py` checks that every skill
  the manifest lists is installed and every installed skill is listed.
