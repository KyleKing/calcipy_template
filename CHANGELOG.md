## 8.4.4 (2026-12-29)

### Fix

- **deps**: update mise-action and tablesort (#34)

## 8.4.3 (2026-12-29)

### Fix

- **ci**: install uv before doneram validates an update (#35)

## 8.4.2 (2026-12-29)

### Fix

- **deps**: update pins and use Intel macOS runners (#30)

## 8.4.1 (2026-12-29)

### Fix

- **docs**: describe the release steps that calcipy leaves to you (#33)

## 8.4.0 (2026-12-29)

### Feat

- **ci**: test only the oldest and newest Python (#32)

## 8.3.0 (2026-12-29)

### Feat

- support Python 3.15 (#31)

## 8.2.0 (2026-12-20)

### Feat

- **hooks**: refuse owner commits off main

## 8.1.2 (2026-12-15)

### Fix

- **ci**: sync with a managed Python so CI meets the project's patch floor

## 8.1.1 (2026-12-15)

### Fix

- **lint**: require ruff 0.17.7 and use its renamed rule selectors

## 8.1.0 (2026-12-15)

### Feat

- add is_private to skip publishing docs for private repositories

## 8.0.0 (2026-12-15)

### Feat

- **docs**: configure Zensical natively and deploy docs with GitHub Pages actions

## 7.0.3 (2026-12-02)

### Fix

- call the run task for code tags in the docs workflow

## 7.0.2 (2026-12-02)

### Fix

- collect code tags in the docs workflow instead of a pre-push hook
- keep a project's own noxfile through copier updates
- keep project ignore rules that copier rejects at the end of .gitignore
- **ci**: mint a GitHub App token for the freshness PR when the app secrets exist

## 7.0.1 (2026-12-02)

### Fix

- set Python floor and default to 3.11.5

## 7.0.0 (2026-12-02)

### Feat

- require Python 3.11.5 or later

## 6.3.4 (2026-12-02)

### Fix

- **ci**: push the bump commit and its tag atomically

## 6.3.3 (2026-12-02)

### Fix

- bump doneram to v3.2.2

## 6.3.2 (2026-12-02)

### Fix

- install uv in the Freshness workflow and bump pinned tool versions

## 6.3.1 (2026-12-02)

### Fix

- keep project dependency groups apart from template-owned ones so updates merge
- render each test Python once, keep project dependencies and ignore rules across updates

## 6.3.0 (2026-12-01)

### Feat

- ship a default .vale.ini so lint.prose runs in generated projects

## 6.2.0 (2026-12-01)

### Feat

- replace the generated noxfile with mise test tasks

## 6.1.0 (2026-12-01)

### Feat

- set ruff required-version in generated projects

## 6.0.0 (2026-12-01)

### Feat

- require Python 3.11 and fix the generated pyright, ty, and import checks

## 5.5.2 (2026-09-01)

### Fix

- guard the PR step on a string so an empty output cannot throw

## 5.5.1 (2026-09-01)

### Fix

- lock pkl for the platforms CI installs on

## 5.5.0 (2026-09-01)

### Feat

- **doneram**: own generated pins in the template, ship a local-pins config

## 5.4.0 (2026-08-31)

### Feat

- track mirrors-prettier's pinned 4.0.0 alpha
- track mdformat and shellcheck-py pre-commit hook pins
- template the doneram config and freshness workflow into generated projects
- track CDNJS and pre-commit hook pins in doneram config

## 5.3.2 (2026-08-31)

### Fix

- **ci**: lock actionlint download URLs so mise can install it

## 5.3.1 (2026-08-31)

### Fix

- **ci**: lock actionlint so the workflow lint job can install it

## 5.3.0 (2026-08-31)

### Feat

- **ci**: self-test the template and hand pins to doneram

### Fix

- raise the minimum Python to the floor calcipy actually requires

## 5.2.0 (2026-08-31)

### Feat

- **ci**: verify the published package installs from PyPI

### Fix

- **ci**: quote GITHUB_PATH and silence the intentional APPLY_FLAG split
- **freshness**: show SHAs for branch-pinned actions

## 5.1.1 (2026-08-04)

### Fix

- correct the mdformat-slw version
- migrate ruff noqa codes to named rules

## 5.1.0 (2026-08-02)

### Feat

- template-owned AGENTS.md with AGENTS.local.md for project guidance
- ship AGENTS.md with CLAUDE.md pointer, preserve per-directory AGENTS.md

### Fix

- switch to mdformat-slw for markdown

## 5.0.3 (2026-07-27)

### Fix

- **prek**: exclude ctt per-case copier answers files

### Refactor

- **lint**: select ruff rules by name instead of code

## 5.0.2 (2026-07-27)

### Fix

- **lint**: ignore RUF105 so the lint-fix hook converges

## 5.0.1 (2026-07-05)

### Fix

- **docs**: use project_name for Trusted Publisher repository field

## 5.0.0 (2026-07-05)

### Feat

- **docs**: support Zensical migration in generated projects
- add CDNJS update checker script and design plan

## 4.0.14 (2026-04-06)

### Fix

- run calcipy hooks locally

## 4.0.13 (2026-03-25)

### Fix

- restrict commitizen version changes

## 4.0.12 (2026-03-24)

### Fix

- address uv warnings

## 4.0.11 (2026-01-30)

### Fix

- finish CI migration to uv
- include GitHub Release on publish

## 4.0.10 (2026-01-30)

### Fix

- update CI workflow versions

## 4.0.9 (2026-01-29)

### Fix

- add uv.lock to version files

## 4.0.8 (2026-01-29)

### Fix

- migrate to calcipy 6.0.0b3

## 4.0.7 (2026-01-28)

### Fix

- only run testpypi on dispatch
- run uv migration with git references

### Refactor

- minor cleanup

## 4.0.6 (2026-01-24)

### Fix

- only publish on versioned tags
- improve poetry-to-uv migration robustness

### Refactor

- clarify Code Tags

## 4.0.5 (2026-01-22)

### Fix

- improve ruff rules
- simplify the poetry-to-uv migration script

## 4.0.4 (2026-01-22)

### Fix

- use presence of poetry.lock to indicate the need for migration

## 4.0.3 (2026-01-22)

### Fix

- handle corallium upgrade

## 4.0.2 (2026-01-22)

### Fix

- improve poetry-to-uv migration (and run)

## 4.0.1 (2026-01-22)

### Fix

- continue migration from poetry to uv

## 4.0.0 (2026-01-19)

### Feat

- add trusted publisher workflow
- support poetry to uv migration

## 3.1.2 (2025-11-21)

### Fix

- apply prettier to css

### Refactor

- use _log instead of print in cleanup script

## 3.1.1 (2024-12-07)

### Fix

- updates for pre-commit and ruff
- remove unused stale extra

### Refactor

- pre-commit doesn't need to be a jinja template

## 3.1.0 (2024-11-07)

### Feat

- improve beartype configuration

### Fix

- recommend future.annotations over deprecated syntax

## 3.0.0 (2024-11-07)

### Feat

- remove calcipy packaging lock

## 2.2.1 (2024-11-01)

### Fix

- remove pydantic configuration

## 2.2.0 (2024-10-30)

### Feat

- remove Github Labeler

## 2.1.1 (2024-10-30)

### Fix

- update github-labeler to match example

## 2.1.0 (2024-10-08)

### Feat

- remove pylint

### Fix

- bump minimum copier version

## 2.0.5 (2024-10-05)

### Fix

- raise beartype threshold for errors

## 2.0.4 (2024-10-05)

### Fix

- ignore type-checking block fixes from ruff

## 2.0.3 (2024-08-20)

### Fix

- resolve issues flagged by recent versions of ruff
- remove unused Graphviz and other cleanup

## 2.0.2 (2024-07-06)

### Fix

- use calcipy v4.0.0

## 2.0.1 (2024-07-05)

### Fix

- use calcipy.tags with missing pyyaml patch

## 2.0.0 (2024-07-05)

### Feat

- upgrade for calcipy v4

### Fix

- **wheel**: don't distribute top-level LICENSE file

## 1.10.8 (2024-07-05)

### Fix

- update mdformat-mkdocs and ruff config
- remove yamllint
- quieter cleanup script

### Refactor

- simplify logging for post-setup script
- improve pyproject sync script
- fix formatting issues

## 1.10.7 (2024-06-16)

### Fix

- bump minimum calcipy for path quoting fix
- separate beartype type check config from package init
- sync ruff and mypy config to top-level pyproject.toml
- use remove-if-found for more general cleanup

## 1.10.6 (2024-06-12)

### Fix

- provide file config for mypy

## 1.10.5 (2024-06-10)

### Fix

- partially exclude syrupy JSON snapshots from pre-commit
- stricter mypy and pyright configs

## 1.10.4 (2024-06-07)

### Fix

- update poetry-version
- allow unlimited kwargs to functions

## 1.10.3 (2024-06-07)

### Fix

- simplify ruff and mypy configuration
- remove absolufy-imports

## 1.10.2 (2024-06-07)

### Fix

- remove install_extras from copier config

## 1.10.1 (2024-06-07)

### Fix

- remove flake8 config
- merge (a shorter) mypy config with pyproject.toml
- merge ruff config into pyproject.toml

## 1.10.0 (2024-06-07)

### Feat

- minimize redundancy in pre-commit
- add py.typed

## 1.9.14 (2024-04-18)

### Fix

- ignore PLC2701 in tests

### Refactor

- defer removal of JSON config

## 1.9.13 (2024-03-29)

### Fix

- use github_token to push the version
- update Actions

## 1.9.12 (2024-03-28)

### Fix

- update Actions

## 1.9.11 (2024-03-27)

### Fix

- bump minimum mdformat-mkdocs version

## 1.9.10 (2024-03-19)

### Fix

- it's wikilink, not wikilinks!

## 1.9.9 (2024-02-24)

### Fix

- move toml-sort config to pyproject.toml for nvim

## 1.9.8 (2024-02-19)

### Fix

- update ruff.toml for latest ruff

## 1.9.7 (2023-12-31)

### Fix

- update prettier
- upgrade mdformat-mkdocs
- reformat the STYLE GUIDE
- remove competing number/bullet code

## 1.9.6 (2023-12-10)

### Fix

- exclude syrupy output from trailing whitespace hook

### Refactor

- sync pre-commit

## 1.9.5 (2023-12-10)

### Fix

- remove incorrect use-implicit and defer typing-alias to ruff

## 1.9.4 (2023-12-10)

### Fix

- migrate to pylintrc v3

## 1.9.3 (2023-11-21)

### Fix

- use Python 3.12.0 locally and minor refactors

## 1.9.2 (2023-11-21)

### Fix

- remove pipx cache
- remove CodeQL Action

## 1.9.1 (2023-11-09)

### Fix

- replace deprecated mkdocs_material_extensions emoji

## 1.9.0 (2023-11-06)

### Feat

- try preview version of ruff

### Fix

- patch mdformat-mkdocs for pre-commit

## 1.8.3 (2023-09-13)

### Fix

- ignore all F401 from flake8

## 1.8.2 (2023-09-12)

### Fix

- update workflow dependencies

## 1.8.1 (2023-09-08)

### Fix

- cache pipx in CI pipeline

## 1.8.0 (2023-09-07)

### Feat

- drop Python 3.8
- remove RUF100 and add external-noqa setting

### Refactor

- sync with ctt

## 1.7.13 (2023-08-14)

### Fix

- raise minimums for dependencies
- exclude beartype logic from test coverage

## 1.7.12 (2023-08-14)

### Fix

- support Python <3.11

## 1.7.11 (2023-08-14)

### Fix

- filter all PEP-585 warnings
- ignore unimportant failures because of Python 3.8 beartype warnings

## 1.7.10 (2023-08-13)

### Fix

- allow Runtime Typechecking Mode for tests to be configurable
- update pre-commit

## 1.7.9 (2023-08-13)

### Fix

- drop CALCIPY prefix

## 1.7.8 (2023-08-12)

### Fix

- update ruff import rules
- correct the error message for invoke.task

## 1.7.7 (2023-08-05)

### Fix

- switch to a generic prefix

## 1.7.6 (2023-08-02)

### Fix

- use public export for default beartype warnings

## 1.7.5 (2023-07-31)

### Fix

- remove duplicate comments

## 1.7.4 (2023-07-30)

### Fix

- use options key for mkdocstrings

## 1.7.3 (2023-07-22)

### Fix

- import Self from typing extensions instead of beartype

## 1.7.2 (2023-07-22)

### Fix

- refactor to resolve pyright and mypy errors

## 1.7.1 (2023-07-22)

### Fix

- refactor configuration into function to encapsulate variables

## 1.7.0 (2023-07-22)

### Feat

- use beartype_this_package

## 1.6.28 (2023-07-22)

### Refactor

- activate pylint valid naming rules

## 1.6.27 (2023-07-17)

### Fix

- keep leading whitespace on install_extras

## 1.6.26 (2023-07-17)

### Fix

- resolve truthy warning from yamllint
- correct non-determinism in .ctt output
- correct error in variable name
- exclude cassette files from yamllint

## 1.6.25 (2023-07-17)

### Fix

- update pre-commit
- skip RUF013 until supported by pyright

## 1.6.24 (2023-06-24)

### Fix

- don't delete yamllint

### Refactor

- suppress pre-commit errors on Python code
- sync .ctt configuration with top-level pre-commit

## 1.6.23 (2023-06-23)

### Fix

- import Any from typing rather than beartype
- run pre-commit
- update editorconfig for lua and shell
- sync pre-commit config with .ctt
- resolve yamllint error for empty-values
- add yamllint config

### Refactor

- run pre-commit on .ctt output

## 1.6.22 (2023-06-23)

### Fix

- typo in if extends_calcipy for the script.py file
- add companion yamllint to prettier in pre-commit

## 1.6.21 (2023-06-21)

### Fix

- filter TD001 for FIXME

## 1.6.20 (2023-06-17)

### Fix

- use the _CONFIG rather than template for the post-generation script help text
- bump calcipy in pre-commit for latest ruff

## 1.6.19 (2023-06-17)

### Fix

- format with toml-sort

## 1.6.18 (2023-06-17)

### Fix

- ignore new ruff 'FIX00#' rules

## 1.6.17 (2023-06-16)

### Fix

- update the instructions post-update
- remove unnecessary copier question defaults

## 1.6.16 (2023-06-06)

### Fix

- upgrade to copier 8

## 1.6.15 (2023-06-06)

### Refactor

- update Action removal script to loop

## 1.6.14 (2023-06-01)

### Fix

- actively remove the upgrade-dependencies workflow

## 1.6.13 (2023-06-01)

### Fix

- correct formatting for pre-commit config

## 1.6.12 (2023-06-01)

### Fix

- properly configure the prettier hook
- remove Upgrade Dependencies workflow

## 1.6.11 (2023-05-24)

### Fix

- simplify issue templates

## 1.6.10 (2023-05-24)

### Fix

- escalate warnings to errors in pytest
- remove extra whitespace in ruff configuration

## 1.6.9 (2023-05-23)

### Fix

- actually ignore the new TD002 & TD003

## 1.6.8 (2023-05-23)

### Fix

- ignore the new TD002 & TD003

## 1.6.7 (2023-05-22)

### Fix

- remove TODO comments that were appearing in the downstream Code Tag Summaries

## 1.6.6 (2023-05-22)

### Fix

- remove pyupgrade runtime typing configuration

## 1.6.5 (2023-05-17)

### Fix

- expand ADR section in docs

### Refactor

- recreate .ctt/

## 1.6.4 (2023-05-13)

### Fix

- make pylint more strict

## 1.6.3 (2023-04-22)

### Fix

- remove unused ADR directory and logic

## 1.6.2 (2023-04-09)

### Fix

- make post-validation script more robust

## 1.6.1 (2023-04-09)

### Fix

- actually call the validation logic

## 1.6.0 (2023-04-09)

### Feat

- validate the copier config post-install

### Fix

- set extends Calcipy to False by default
- use new sort-keys from toml-sort

## 1.5.0 (2023-04-08)

### Feat

- add pre-commit autoupdate

### Fix

- bump calcipy version

## 1.4.3 (2023-04-06)

### Fix

- bump default poetry version

## 1.4.2 (2023-04-06)

### Fix

- remove mdx-truly-sane-lists

## 1.4.1 (2023-04-03)

### Fix

- run CI on changes to dependencies

## 1.4.0 (2023-03-11)

### Feat

- turn on pyright for CI

## 1.3.0 (2023-03-03)

### Feat

- use new 'strict: false' from https://github.com/timvink/mkdocs-git-revision-date-localized-plugin/issues/108

## 1.2.10 (2023-03-02)

### Fix

- bump minimum calcipy in pre-commit
- correct typo in doc_dir

## 1.2.9 (2023-03-02)

### Fix

- **#4**: additional minor link corrections

## 1.2.8 (2023-03-02)

### Fix

- specify the default source url

## 1.2.7 (2023-03-02)

### Fix

- minor cleanup
- **#4**: resolve links from PyPi to documentation site
- remove legacy calcipy output files

### Refactor

- update gitignore and use the new .ruff.toml

## 1.2.6 (2023-02-25)

### Fix

- make scripts.py optional and extend ruff.toml

## 1.2.5 (2023-02-23)

### Fix

- minor logging and pre-commit updates

## 1.2.4 (2023-02-23)

### Fix

- correct typo in mdformat-mkdocs extra & remove duplicate copier-ff

## 1.2.3 (2023-02-23)

### Fix

- make extending calcipy optional

## 1.2.2 (2023-02-23)

### Fix

- update version of calcipy pre-commit

## 1.2.1 (2023-02-23)

### Fix

- use calcipy pre-commit instead of local
- remove trailing comma from template

## 1.2.0 (2023-02-23)

### Feat

- remove include_all

### Fix

- replace shoal references with calcipy and corallium
- set known_first_party to the package name

## 1.1.0 (2023-02-22)

### Feat

- use regex rules for commitizen

### Fix

- don't specify venvPath for pyright

## 1.0.3 (2023-02-21)

### Fix

- update ruff.toml
- assign the right permissions for workflows

## 1.0.2 (2023-02-21)

### Fix

- add missing ruff.toml and minor patches

## 1.0.1 (2023-02-21)

### Fix

- correct the logic in the post-generation script

## 1.0.0 (2023-02-20)

### Feat

- migrate to calcipy v1!

### Fix

- add cz back to pyproject.toml
- correct copier post generation JSON

## 0.18.2 (2023-02-08)

### Fix

- switch to mdformat-mkdocs, prettier, and drop taplo

## 0.18.1 (2023-02-07)

### Fix

- bump poetry minimum version

### Refactor

- use encoding in tests

## 0.18.0 (2023-01-10)

### Feat

- use MkDocs new watch feature

### Fix

- resolve issues flagged by actionlint
- use only the major and minor version for CI

## 0.17.7 (2022-12-05)

### Fix

- bump default Python to 3.8.12

## 0.17.6 (2022-12-04)

### Fix

- make the PR template less bad

## 0.17.5 (2022-11-29)

### Fix

- CodeQL configuration can't be in the workflows dir
- mypy uses "type: ignore" not the other order

## 0.17.4 (2022-11-27)

### Fix

- make the noxfile only part of include_all
- add watch directory to mkdocstrings

## 0.17.3 (2022-11-27)

### Fix

- move CodeQL to configuration file
- use title case A for mkdocs section-index

## 0.17.2 (2022-11-21)

### Fix

- switch css to _styles for consistency

## 0.17.1 (2022-11-20)

### Fix

- ignore end of file new line in answer file
- correct URLs for documentation site

## 0.17.0 (2022-11-20)

### Feat

- add ctt!
- support Python 3.11 (tomllib and calcipy.pythons)

### Fix

- remove tab navigation in doc site

## 0.16.3 (2022-11-13)

### Fix

- correct indent error on CodeQL Pipeline

## 0.16.2 (2022-11-13)

### Fix

- use the project_name where appropriate

## 0.16.1 (2022-11-13)

### Fix

- the repository URL must use the package_name instead of python

### Refactor

- introduce a single variable for the repo_url

## 0.16.0 (2022-11-12)

### Feat

- bump minimum copier version to resolve warning

### Fix

- suppress TC003
- begin excluding false positives from CodeQL

## 0.15.11 (2022-11-06)

### Fix

- switch the actual package_template to use pyproject-fmt

## 0.15.10 (2022-11-06)

### Fix

- switch to latest repo for pyproject-fmt

## 0.15.9 (2022-10-28)

### Fix

- source documentation was only being built for calcipy

## 0.15.8 (2022-10-28)

### Fix

- merge flake8 config from pft
- convert pylintrc to jinja for min_py
- simpify pylintrc

## 0.15.7 (2022-10-19)

### Fix

- bump default poetry to 1.2.2

## 0.15.6 (2022-10-19)

### Fix

- further minor improvements to the post-generate script help text

## 0.15.5 (2022-10-19)

### Fix

- typo in generation script

## 0.15.4 (2022-10-19)

### Fix

- make the printed generation message conditional

## 0.15.3 (2022-10-18)

### Fix

- move auto_format from pre-commit to doit when not include_all
- reflect auto-fixes into template files

## 0.15.2 (2022-10-18)

### Fix

- the in-file-name if doesn't work with .jinja

## 0.15.1 (2022-10-18)

### Fix

- reduce default task list

## 0.15.0 (2022-10-18)

### Feat

- add include_all to support skipping excess files

### Refactor

- drop hard-coded Jinja syntax

## 0.14.0 (2022-10-16)

### Feat

- add puml diagram builder

### Fix

- re-add mkdocs site-url

## 0.13.3 (2022-10-12)

### Fix

- set minimum Python version for flake8
- remove redundant required arguments

## 0.13.2 (2022-10-05)

### Fix

- make ADR optional

## 0.13.1 (2022-10-02)

### Fix

- remove redundant sourcery rules to flake8 plugins

## 0.13.0 (2022-09-27)

### Feat

- add custom styles for mkdocstrings
- add mkdocs-based docstrings

### Fix

- format jinja doc_dir name

## 0.12.2 (2022-09-26)

### Fix

- run labeler GHA less frequently

## 0.12.1 (2022-09-26)

### Fix

- doit task is check_types

## 0.12.0 (2022-09-26)

### Feat

- merge mypy.ini from pytest-cache-assert

## 0.11.0 (2022-09-25)

### Feat

- add type_check to CI

### Fix

- correct for extra whitespace in jinja sourcery template

## 0.10.3 (2022-09-25)

### Fix

- remove duplicate PR Template

## 0.10.2 (2022-09-20)

### Fix

- drop nox check_security and run in doit instead

## 0.10.1 (2022-09-18)

### Fix

- set Python version as major.minor for Sourcery

## 0.10.0 (2022-09-17)

### Feat

- add CodeQL workflow

### Fix

- remove check_safety from nox

## 0.9.5 (2022-09-17)

### Fix

- update pre-commit files

### Refactor

- convert sourcery to jinja template to use min_py version
- remove relative-import rule from sourcery

## 0.9.4 (2022-09-17)

### Fix

- suppress unimportant yamllint length errors

## 0.9.3 (2022-09-17)

### Fix

- skip Ubuntu for test matrix

## 0.9.2 (2022-09-17)

### Fix

- bump poetry version to match lock file
- configurable development_branch target for dep upgrades
- remove trailing space and cleanup comments

## 0.9.1 (2022-09-17)

### Fix

- don't remove sourcery file post-update

## 0.9.0 (2022-09-17)

### Feat

- init sourcery file with Google rules

## 0.8.4 (2022-09-13)

### Fix

- last set of escaped brackets

## 0.8.3 (2022-09-13)

### Fix

- last one?

## 0.8.2 (2022-09-12)

### Fix

- escape matrix.python-version

## 0.8.1 (2022-09-12)

### Fix

- escape matrix.os

## 0.8.0 (2022-09-12)

### Feat

- support minimum_python setting

## 0.7.6 (2022-08-07)

### Fix

- also remove bump version default shell

## 0.7.5 (2022-08-07)

### Refactor

- remove most suggested Github issue tags

## 0.7.4 (2022-08-07)

### Refactor

- set default for CNAME

## 0.7.3 (2022-08-06)

### Fix

- bump minimum calcipy

## 0.7.2 (2022-08-06)

### Refactor

- use conventional commit for PR title

## 0.7.1 (2022-08-05)

### Fix

- use copyright year

## 0.7.0 (2022-08-05)

### Feat

- sync with latest calcipy

## 0.6.4 (2022-08-02)

### Refactor

- update onboarding script

## 0.6.3 (2022-02-27)

### Fix

- remove requirements file if found

## 0.6.2 (2022-02-27)

### Fix

- try moving .doit.db outside of git for pre-commit runners

## 0.6.1 (2022-02-27)

### Fix

- run poetry install regardless of cache hit
- add dispatch for manual re-runs

## 0.6.0 (2022-02-27)

### Fix

- apply patches from Calcipy for Github Actions
- remove AppVeyor completely

### Feat

- remove Sourcery and DeepSource

## 0.5.3 (2022-02-23)

### Fix

- correct issues with templates

## 0.5.2 (2022-02-23)

### Fix

- escape curly brackets on two lines

## 0.5.1 (2022-02-23)

### Fix

- correctly escape brackets

## 0.5.0 (2022-02-23)

### Feat

- add shellcheck as a pre-commit task!
- add fix to pre-commit for cassettes
- drop Appveyor
- add Github Actions developer for Calcipy

### Fix

- merge action fixes from calcipy

## 0.4.2 (2022-02-20)

### Feat

- add beautysh

## 0.4.1 (2022-02-20)

### Refactor

- apply mdformat

### Fix

- use author name in Github templates

## 0.4.0 (2022-02-20)

### Feat

- add mdformat pre-commit
- remove pyup

## 0.3.6 (2022-02-18)

## 0.3.5 (2022-02-18)

### Feat

- **#3**: add Changelog link for PyPi to toml

## 0.3.4 (2022-02-18)

### Fix

- replace git url with published cz_legacy package on PyPi

## 0.3.3 (2022-02-18)

## 0.3.2 (2022-02-18)

### Refactor

- more yaml corrections

## 0.3.1 (2022-02-18)

## 0.3.0 (2022-02-17)

### Refactor

- resolve yaml inconsistencies
- apply yamlfix
- remove workarounds of beartype type warning

### Fix

- tables.js should be in doc_dir

## 0.2.3 (2021-12-08)

### Fix

- update gitignore for doc files

## 0.2.2 (2021-12-08)

### Feat

- add placeholder check_imports
- add CNAME

### Fix

- make migration more reliable
- repair copier tasks and merge with calcipy improvements

## 0.2.1 (2021-06-06)

### Fix

- 0.2.0 was failing with [[ -f ... ]]  check

## 0.2.0 (2021-06-05)

## 0.0.11 (2021-06-05)

### Fix

- errors found in troubleshooting the calcipy test_project

## 0.0.10 (2021-06-05)

### Fix

- remove rstrip - leave up to user to fix
- try to rstrip trailing slashes from doc_dir

## 0.0.9 (2021-06-05)

### Feat

- move isort into toml
- move docs into subdirectory for calcipy 0.2.0

## 0.0.8 (2021-06-04)

### Feat

- apply improvements from calcipy

### Refactor

- apply yaml lint fixes

### Fix

- accidentally dropped .jinja from bug report

## 0.0.7 (2021-05-26)

### Fix

- correct errors in 0.0.6. Fix doc_dir path

## 0.0.6 (2021-05-26)

### Feat

- apply updates for calcipy  ad148bc

### Fix

- use an empty string if extras are None

## 0.0.5 (2021-05-23)

### Feat

- add AppVeyor and new questions

### Fix

- add note to set to push for labeler

## 0.0.4 (2021-04-25)

### Fix

- isort file should have isort (not settings)

## 0.0.3 (2021-04-25)

### Fix

- correct last error in package_name_py

## 0.0.2 (2021-04-25)

### Fix

- minor errors in 0.0.1

## 0.0.1 (2021-04-25)

### Feat

- add default pytest files from calcipy
- initialize copier project

### Fix

- move isort to separate file
