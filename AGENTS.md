# AGENTS.md

Guidance for AI agents and developers working in this repository.

## Project status

**wanzhuo** is currently a scaffold repository. It contains only:

- `README.md` — project title and placeholder content
- `LICENSE` — Apache 2.0
- `.gitignore` — Python-oriented template (suggests future Python development)

There is **no application source code**, dependency manifest (`requirements.txt`, `pyproject.toml`, `package.json`, etc.), test suite, linter configuration, CI workflow, or service definitions yet.

## Cursor Cloud specific instructions

### Services

No services need to be started. There is no API, database, queue, or frontend in this repository.

### Dependency installation

There are no project dependencies to install. The VM update script is a no-op (`true`).

When application code and a dependency manifest are added, update the VM update script to run the appropriate install command (for example `pip install -r requirements.txt`, `uv sync`, or `npm install`).

### Lint / test / run

| Task | Status | Command |
|------|--------|---------|
| Lint | Not configured | — |
| Tests | Not configured | — |
| Run app | Not applicable | — |

To verify the repository is in a healthy state:

```bash
git status
python3 scripts/verify_env.py
```

### Toolchain notes

- Python 3.12+ and `pip` are available on the VM.
- Node.js is available if a JavaScript frontend is added later.
- Docker is not required for the current repository contents.

### Adding an application

When implementing the first version of wanzhuo:

1. Add source code under a conventional layout (for example `src/` or `app/`).
2. Add a dependency manifest and document setup in `README.md`.
3. Add lint and test tooling; wire commands into this file.
4. Update the VM update script with the install command for the chosen package manager.
