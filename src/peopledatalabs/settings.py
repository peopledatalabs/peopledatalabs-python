"""
A settings singleton to share settings across different modules of the package.
"""

from typing import Optional

from pydantic.dataclasses import dataclass

from .utils import HttpUrlStr


@dataclass
class Settings:
    """
    Singleton holding app's settings.
    """

    api_key: Optional[str] = None
    base_path: HttpUrlStr = "https://api.peopledatalabs.com/"
    log_level: Optional[str] = None
    log_format: str = "{asctime} [{levelname}] - {name}.{funcName}: {message}"
    version: str = "v5"
    version_re: str = r"^v[0-9]$"
    sandbox_base_path: HttpUrlStr = "https://sandbox.api.peopledatalabs.com/"
    sdk_version: str = "6.4.13"


settings = Settings()
