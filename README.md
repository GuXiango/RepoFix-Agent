# RepoFix Agent

An AI-powered autonomous code repair agent.

## Overview

RepoFix Agent aims to autonomously analyze code
repositories, locate bugs, modify code, and verify
fixes through automated tests.

## Requirements

- Python 3.12
- uv
- Git

## Installation

```bash
uv sync --locked
```

## Configuration

Copy `.env.example` to `.env` and configure
the required environment variables.

## Usage

```bash
uv run repofix
```

## Development

Run tests:

```bash
uv run pytest
```

Check code quality:

```bash
uv run ruff check .
uv run ruff format --check .
uv run pyright
```

## Project Structure

- `src/repofix/agent`: Agent workflow
- `src/repofix/llm`: Model integration
- `src/repofix/tools`: Agent tools
- `src/repofix/workspace`: Workspace management
- `tests`: Automated tests

## Roadmap

- [x] Project initialization
- [ ] Workspace and tool system
- [ ] LLM integration
- [ ] Agent workflow
- [ ] Automated repair and verification
- [ ] Evaluation system