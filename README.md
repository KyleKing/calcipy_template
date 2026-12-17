# Copier Calcipy

Copier template for Python packages built on [calcipy](https://github.com/KyleKing/calcipy). `copier update` keeps generated projects current.

## Quick Start

```sh
# Install uv if you haven't already
brew install uv
# Install copier globally with pipx or use your preferred method
pipx install copier

# For end users, get the template with the below snippet. Replace dest_folder_name (can use ".")
copier copy --UNSAFE gh:KyleKing/calcipy_template dest_folder_name

# Updates can be retrieved with:
copier update . --UNSAFE
# I personally have aliases for:
alias copier-update='copier update --UNSAFE --conflict=rej'
alias copier-auto-update='copier-update --defaults'
```

## Alternatives

This template serves my own projects. These templates may fit yours better:

- [pawamoy/copier-poetry](https://github.com/pawamoy/copier-poetry) or [pawamoy/copier-pdm](https://github.com/pawamoy/copier-pdm) (both inspired this template)
- [cjolowicz/cookiecutter-hypermodern-python](https://github.com/cjolowicz/cookiecutter-hypermodern-python)

## Git object format

This template has no `git_object_format` question and assumes a sha1 repository. A sha256 repository needs `GIT_DEFAULT_HASH=sha256` for `copier update`, and a sha1 repository cannot switch later without a history rewrite. See [git-object-format.md](https://github.com/KyleKing/my_go_template/blob/main/docs/git-object-format.md).

## Local Development

```sh
# Local changes need to be committed to take effect (at a later point squash all "tmp" commits)
git add . && git commit -m "tmp" && copier . ../test_template  --UNSAFE --conflict=rej --vcs-ref=HEAD

# For testing update from within the target directory
#   Note: make sure to commit changes in test directory before running copier
#   If not, after answering all of the questions, you may see this error and need to restart:
#     "Destination repository is dirty; cannot continue. Please commit or stash your local changes and retry."
cd test_template
copier copy --UNSAFE ../calcipy_template .
copier update . --UNSAFE --conflict=rej --defaults
```

## Keeping Pinned GitHub Actions Fresh

`package_template`'s workflows pin actions by commit SHA with the version as a trailing comment (e.g. `actions/checkout@<sha> # v6.1.0`). Dependabot can't see these: they're wrapped in `{% raw %}` blocks, and pointing it at the rendered `.ctt/default` mirror doesn't work either, since that mirror regenerates from the jinja source and reverts any bump made there. A scheduled [`freshness-check.yml`](.github/workflows/freshness-check.yml) workflow handles this instead, and the same check can be run locally without waiting for its Monday schedule:

```sh
mise run freshness              # report drift only
mise run freshness -- --apply   # patch drifted pins (SHA + version comment) in place
```

Regenerate `.ctt/default` afterward (`ctt`) so the copier-template-tester pre-commit hook stays green.

## Releases

A push to `main` bumps the version from [`commitizen` rules (`fix`, `feat`, and so on)](https://commitizen-tools.github.io/commitizen/)

This repository is trunk-based: commit small Conventional Commits straight to `main` and push, with no feature branches or pull requests for the maintainer's own changes, so the push is the release step. Pull `main` before pushing, because the bump commit moves it. Contributors other than the maintainer fork the repository and open a pull request. Projects generated from this template release manually with `./run release` instead.

## Python Version Floor

`minimum_python` must be `minimum_python_floor` (`3.11.5`) or later. `minimum_python_short` and `supported_pythons` derive from it, and the validator and default share it. The `7.0.0` migration raises a lower recorded answer to the floor before `copier update` re-reads the answers. It repeats `3.11.5` because copier does not expose hidden questions to migration commands, so change both together.

mise cannot install every 3.11 patch (3.11.5 fails the GitHub attestation check), so `mise.toml` pins `mise_python_minimum` (at least `3.11.18`) for the minimum-version test task while `requires-python` keeps the floor.
