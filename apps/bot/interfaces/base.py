from abc import ABC, abstractmethod
import logging

logger = logging.getLogger(__name__)


class BaseInterface(ABC):
    """
    Abstract Base Class for all Leon platform interfaces.
    Whether it's Discord, Bluesky, Twitter, or Mastodon,
    they all must implement these core lifecycle methods.
    """

    def __init__(self, name: str):
        self.name = name
        self.logger = logging.getLogger(f"leon.interface.{self.name.lower()}")

    @abstractmethod
    async def start(self) -> None:
        """Initialize the client and connect to the platform."""
        pass

    @abstractmethod
    async def stop(self) -> None:
        """Gracefully disconnect from the platform."""
        pass

    @abstractmethod
    async def send_message(self, content: str, target_id: str, **kwargs) -> None:
        """Send a message to a specific target on the platform."""
        pass
