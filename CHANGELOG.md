# Changelog

All notable changes to this project are documented here, in
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) shape.

## [Unreleased]

### Added

- `tests/test_main.py`: the streaming request, with `requests` and the SSE client faked (no network).

### Changed

- `test.sh` runs on the verbose runner (dotfiles D111): preamble, [n/N] steps, last output lines, state emoji; `-v` streams (default under CI), `-q`, `--list`, `<step>`, `NO_EMOJI=1`.
- CI runs `./init.sh` and `./test.sh` on Python 3.11 with SHA-pinned actions (D108); ruff and
  `requests` are pinned in `requirements.txt`, and `test.sh` runs ruff from the venv.

### Fixed

- The streaming client printed `choices[0].text`, which chat-completion chunks don't have
  (`KeyError` on the first chunk); it prints `choices[0].delta.content`.
- CI is green again (red since 2026-10-22: unpinned ruff had dropped `--format`).
