"""
Utility scripts which do not strictly belong to any other module.
"""

import functools

from typing_extensions import Annotated

from pydantic import AfterValidator, HttpUrl, TypeAdapter

from .errors import EmptyParametersException


_http_url_adapter = TypeAdapter(HttpUrl)


def _validate_http_url(value: str) -> str:
    """
    Validates that value is an HTTP(S) URL but keeps it as a plain string.

    Pydantic v2's HttpUrl is no longer a str subclass and normalizes the
    URL (e.g. adding a trailing slash), which breaks the string concatenation
    used to build endpoint URLs. Validating and returning the original
    string keeps the v1 behavior.
    """
    _http_url_adapter.validate_python(value)
    return value


HttpUrlStr = Annotated[str, AfterValidator(_validate_http_url)]


def check_empty_parameters(func):
    """
    Decorator for API request methods which checks if parameters are empty.
    """

    @functools.wraps(func)
    def _check(ref, *args, **kwargs):
        if not kwargs:
            raise EmptyParametersException
        return func(ref, *args, **kwargs)

    return _check
