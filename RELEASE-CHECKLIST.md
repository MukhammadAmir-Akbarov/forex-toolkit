# Release checklist

The repository can build and publish `forex-toolkit`, but publishing is an
owner action. Never create a release tag without the owner's go-ahead and the
checks below. PyPI is optional: until Trusted Publisher is set up, that step
fails on its own and the GitHub Release with the books still goes out.

## One-time PyPI setup

1. Confirm the name at <https://pypi.org/project/forex-toolkit/>. The official
   JSON endpoint returned HTTP 404 on 2026-08-05, so no public project currently
   uses it; availability is only final when PyPI accepts the first release.
2. Create the PyPI project/first release using the account that will own it.
3. In PyPI, open project **Publishing** and add a Trusted Publisher:
   owner `MukhammadAmir-Akbarov`, repository `forex-toolkit`, workflow
   `release.yml`; leave environment blank unless the workflow is updated to use one.
4. Keep 2FA and recovery codes configured. Do not add a PyPI API token to GitHub.

## Before every release

```bash
git status --short
.venv/bin/python -m pytest -q
.venv/bin/python -m build
.venv/bin/python -m twine check dist/*
```

Install the wheel in a fresh virtual environment and run `--help` for all eight
commands listed in `pyproject.toml`. Inspect wheel and sdist contents before tagging.

The tag must exactly match the version, for example version `0.2.0` uses tag
`v0.2.0`. The release workflow now rejects a mismatch before publishing.

Rename `[Unreleased]` in `CHANGELOG.md` to the version: that section becomes the
release notes. Then run the workflow by hand (Actions → Release → Run workflow).
A manual run publishes nothing and keeps the books as the `books` artifact.

## Owner action

Only after the checks:

```bash
git tag -a v0.2.0 -m "forex-toolkit 0.2.0"
git push origin v0.2.0
```

That push creates the GitHub Release and, once Trusted Publisher is set up,
publishes to PyPI. It is intentionally not performed by routine project automation.
