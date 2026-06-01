# Release Threader

Release Threader turns Conventional Commit history into release notes,
maintainer checklists, and a suggested semantic-version bump.

It is intentionally dependency-free so maintainers can run it in small projects,
CI jobs, release branches, and offline scripts without bootstrapping a large
release toolchain.

## Install

```bash
python -m pip install .
```

## Quick Start

Read commits from the current git repository:

```bash
release-threader --from v1.4.0 --to HEAD
```

Read commits from stdin:

```bash
git log --pretty=%s v1.4.0..HEAD | release-threader --stdin
```

Write markdown to a file:

```bash
release-threader --from v1.4.0 --output RELEASE_NOTES.md
```

## Supported Commit Format

Release Threader understands common Conventional Commit messages:

```text
feat(cli): add markdown output
fix(parser): handle scoped breaking changes
docs: document GitHub Actions usage
feat!: drop Python 3.9 support
refactor(api)!: simplify public options
```

It groups commits into:

- Breaking changes
- Features
- Fixes
- Security
- Documentation
- Maintenance

## Example Output

```markdown
# Release notes

Suggested version bump: minor

## Features

- cli: add markdown output

## Fixes

- parser: handle scoped breaking changes

## Maintainer checklist

- [ ] Confirm CI is green
- [ ] Review dependency and security updates
- [ ] Update changelog or release page
- [ ] Tag the release
- [ ] Publish packages or images
```

## Why This Exists

Many open-source projects do not need a hosted release platform, but they still
need consistent release notes. This tool gives maintainers a simple reviewable
artifact that can be pasted into GitHub Releases or used in automation.

## Development

```bash
python -m pip install -e .
python -m unittest discover -s tests
```

## License

MIT
