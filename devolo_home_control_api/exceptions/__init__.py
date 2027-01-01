"""Exceptions used in this package."""
from .device import SwitchingProtected, WrongElementError
from .gateway import GatewayOfflineError, GatewayUnreachableError
from .general import HomeControlConnectionError, MydevoloUnreachableError, WrongCredentialsError, WrongUrlError

__all__ = [
    "GatewayOfflineError",
    "GatewayUnreachableError",
    "HomeControlConnectionError",
    "MydevoloUnreachableError",
    "SwitchingProtected",
    "WrongCredentialsError",
    "WrongElementError",
    "WrongUrlError",
]
