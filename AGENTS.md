# README Arcade

This repository is a playable GitHub README. Keep both main campaigns working.

## Add or edit a stage

1. Read [CONTRIBUTING.md](CONTRIBUTING.md) and [kit/README.md](kit/README.md). Use Python 3.10+ from the repository root. The kit needs no packages, account, tokens or network.
2. For a new level, run `python kit/stage.py new crate your-slug` or `python kit/stage.py new rift your-slug`. Use a unique lowercase slug. Edit only `community/your-slug/stage.txt` as the source for a standard level.
3. Run `python kit/stage.py build`, then `python kit/stage.py check` and `python -m unittest discover -s kit/tests -v`. Fix errors at the source. Generated files start with a marker. Keep that marker and regenerate instead of editing outputs.
4. Play the route printed by the builder in the fork's rendered README. Check a wrong turn, reset, stage list and win. Test Shift in both directions for Time Rift. Verify the D-pad remains readable at phone width.
5. Include the stage folder, its generated files and `community/README.md` in the PR. Review the diff for unrelated changes. After a catalog conflict keep both stage folders and regenerate the index. Use the PR template.

## Scope and invariants

- Use the same coordinates for collision checks and drawing. The cheese is the only goal. Keep play legible without English and without color alone.
- Reuse `ui/` and `kit/`. Keep generated links relative, images self-contained and Markdown compatible with GitHub. No JavaScript, tracking, credentials or external hosting.
- The official campaigns live in `stages/`, `rift/` and `rift-hard/`. The latter two point into immutable Git history. Community builds must leave them and their links untouched. Do not force-push or rewrite history.
- If changing the generator, add regression tests and review regenerated stages. Preserve deterministic output across machines. Keep PR checks read-only and safe for untrusted forks.
- Only contribute original or MIT-compatible work with required attribution. Never publish a PR or push on someone else's behalf without authorization.
