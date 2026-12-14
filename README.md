# Contextrim

**Analyzes Claude Code and Codex session transcripts to report token waste from repeated file reads, oversized tool outputs and context bloat, with concrete suggestions. For heavy agent users trying to control runaway costs.**

Agents frequently reread identical files, generate oversized tool outputs, and let session transcripts bloat, all of which waste valuable tokens and drive up costs.

## Example

<!-- A real command and its REAL pasted output. Run it first. -->

## Install

```bash
pip install -e ".[dev]"
```

## Usage

<!-- The 2-4 commands people actually need, one line each. -->

## How it works

<!-- 3-6 bullets: what it checks, computes or produces. -->

## Limitations

<!-- Honest and short: what it does NOT do, known gaps. -->

## Development

```bash
pip install -e ".[dev]"
pytest -q
ruff check .
```

## License

MIT -- see [LICENSE](LICENSE).
