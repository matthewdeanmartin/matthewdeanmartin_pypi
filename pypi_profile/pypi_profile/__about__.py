"""Metadata for pypi-profile."""

__all__ = [
    "__credits__",
    "__dependencies__",
    "__description__",
    "__keywords__",
    "__license__",
    "__readme__",
    "__requires_python__",
    "__status__",
    "__title__",
    "__version__",
]

__title__ = "pypi-profile"
__version__ = "0.4.0"
__description__ = "The missing PyPI(tm) profile page — link your profile with signatures. Not associated with PSF."
__readme__ = "README.md"
__credits__ = [{"name": "Matthew Martin", "email": "matthewdeanmartin@gmail.com"}]
__keywords__ = ["pypi", "developer-profile", "package-metadata", "plugin-system"]
__license__ = "Apache-2.0"
__requires_python__ = ">=3.11"
__status__ = "4 - Beta"
__dependencies__ = [
    "pluggy>=1.5.0",
    "fastapi>=0.115.0",
    "uvicorn>=0.30.0",
    "jinja2>=3.1.0",
    "pydantic>=2.0.0",
    "prompt-toolkit>=3.0.0",
    "keyring>=25.7.0",
    "py-minisign>=0.13.2",
    "schema-resume-validator>=1.1.0",
    "starlette>=1.11.2",
    "httpx2>=2.0.0",
    "cryptography>=41.0.0",
]
