"""Exceptions occurring when talking to the devolo Home Control central unit."""
from .general import HomeControlConnectionError


class GatewayOfflineError(HomeControlConnectionError):
    """The requested gateway is offline and cannot be used."""

    def __init__(self) -> None:
        """Initialize error."""
        super().__init__("Gateway is offline.")


class GatewayUnreachableError(HomeControlConnectionError):
    """The gateway was not found in the local network and a remote connection is not possible."""

    def __init__(self) -> None:
        """Initialize error."""
        super().__init__("Cannot connect to gateway.")
