# PyPI Profile

A public portfolio for Python package maintainers. Explore the working demo in your browser.

[Browse Matthew Martin’s live PyPI profile](https://matthewdeanmartin.github.io/matthewdeanmartin_pypi/) · [Package portfolio](https://matthewdeanmartin.github.io/matthewdeanmartin_pypi/packages/) · [Résumé](https://matthewdeanmartin.github.io/matthewdeanmartin_pypi/resume/)

[![Matthew Martin’s profile with links to 66 Python packages, six projects, work history, and identity verification.](docs/screenshots/static_site.png)](https://matthewdeanmartin.github.io/matthewdeanmartin_pypi/)

## Packages

| Package | Description |
|--------------------------------------------|------------------------------------------------------------|
| [`pypi_profile/`](pypi_profile/) | Main CLI (`pipx install pypi-profile`). Plugin host. |
| [`matthewdeanmartin/`](matthewdeanmartin/) | Data/plugin package for Matthew Martin's PyPI profile. |
| [`john_doe/`](john_doe/) | Example/test plugin — demonstrates two plugins coexisting. |

## Structure

```
matthewdeanmartin_pypi/
├── pyproject.toml          # uv workspace root
├── Makefile                # delegates to per-package Makefiles
├── pypi_profile/           # pypi-profile package
├── matthewdeanmartin/      # matthewdeanmartin plugin package
└── john_doe/               # john_doe example plugin package
```

## Quickstart

```bash
# Install all packages and dev dependencies into shared venv
uv sync --all-packages

# Run all tests
make test

# Run checks for one package
cd pypi_profile && make check
```

## Plugin system

`pypi-profile` uses [pluggy](https://pluggy.readthedocs.io/) with the entry-point group `pypi_profile.plugins`.
Any installed package that registers this entry point and implements `get_profile_data()` will be discovered
automatically.

## Prior Art

- Keyoxide - https://docs.keyoxide.org/
- Keybase - https://keybase.io/matthewmartin
-

## Package releases

Select the package in **Actions → Prepare Package Release**. KACL-M uses the component’s changelog, updates its version files and the workspace lock, then opens a release PR. After merge, publish that component’s draft GitHub release to upload its verified wheel and source distribution through its registered PyPI publisher.

For the first renderer release after 0.3.0, enter `0.5.0` explicitly. The existing `pypi-profile-v0.4.0` tag points to source that declares 0.3.0. The profile data package has its own version sequence.

- [Renderer changelog](pypi_profile/CHANGELOG.md)
- [Profile data changelog](matthewdeanmartin/CHANGELOG.md)
