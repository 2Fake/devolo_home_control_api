"""General exceptions."""


class HomeControlConnectionError(ConnectionError):
    """Base class for connection problems. They might be temporary, so trying again later can help."""


class MydevoloUnreachableError(HomeControlConnectionError):
    """The devolo Cloud cannot be reached or does not answer properly."""

    def __init__(self) -> None:
        """Initialize error."""
        super().__init__("my devolo cannot be reached.")


class WrongCredentialsError(Exception):
    """Wrong credentials were used."""

    def __init__(self) -> None:
        """Initialize error."""
        super().__init__("Wrong username or password.")


class WrongUrlError(Exception):
    """Wrong URL was used."""

    def __init__(self, url: str) -> None:
        """Initialize error."""
        super().__init__(f"Wrong URL: {url}")
