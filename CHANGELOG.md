# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.1] - 2026-12-13

### Changed

- Bump version to 0.1.1 for release.

## [0.1.0] - 2026-12-13

### Added

- Initial `contextrim` package (version 0.1.0) for analyzing Claude Code and
  Codex session transcripts to report token waste from repeated file reads,
  oversized tool outputs and context bloat.
- `contextrim.analysis.detect_repeated_reads(messages)` helper that scans
  message dicts for read tool calls (`read`, `Read`, `read_file`, `ReadFile`,
  with the path taken from `path`, `file_path` or `file` arguments) and returns
  a mapping of file paths to read counts for files read more than once.
- Test suite covering the package version and repeated-read detection.
