# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.4.0] - 2026-12-31
### Added
- Added portfolio navigation and expandable résumé highlights.
- Enforced Content Security Policy on served profiles and static exports, with locally bundled verification scripts.
- Added a linked live demo and screenshot to the PyPI description.
- Python 3.15 support.

### Changed
- Requires Python 3.11 or newer; Python 3.10 is no longer supported.
- Skip trace support

### Fixed
- Include the HTTP client needed by the static site builder in a clean install.
- Find the installed profile TOML by package name when building or serving a profile.
- Loading TOML from an open binary file no longer fails when the optional `fast` extra (rtoml) is installed.

## [0.3.0] - 2026-05-16
### Changed
- CLI ergonomics improvements

### Fixed
- Live web server now validates correctly
- Live web server can find installed packages with profile data

## [0.2.0] - 2026-05-16
### Added
- Key management
- Better GUI layout and more commands

### Fixed
- Doctor now focuses on pypi-profile things rather than package installation issues
- Live web server validation
- Live web server can find installed packages with profile data

## [0.1.0] - 2026-05-16
### Added
- Initial release
- Full rewrite with complete feature set
- Minisign support
- JSON-resume integration
- GitHub Actions workflows with security hardening
- Static site publication
- Public key ingestion
- Keyring support for easier signing
- Live and local verification modes
- Interactive GUI for profile signing

[0.4.0]: https://github.com/matthewdeanmartin/matthewdeanmartin_pypi/compare/d49b635b415d15e49c3baefc75d1703bee0d4ac0...pypi-profile-v0.4.0
[0.3.0]: https://github.com/matthewdeanmartin/matthewdeanmartin_pypi/compare/e8b0dd41eafdefeccba6f95cda28abe23130bca9...d49b635b415d15e49c3baefc75d1703bee0d4ac0
[0.2.0]: https://github.com/matthewdeanmartin/matthewdeanmartin_pypi/compare/d71ab7bb2070d84b21bd8dc5d7e1c09c638e0474...e8b0dd41eafdefeccba6f95cda28abe23130bca9
[0.1.0]: https://github.com/matthewdeanmartin/matthewdeanmartin_pypi/tree/d71ab7bb2070d84b21bd8dc5d7e1c09c638e0474
