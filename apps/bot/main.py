import asyncio
import logging
from rich.logging import RichHandler

from leon.core.config import settings
from leon.interfaces.discord.client import DiscordInterface
from leon.interfaces.bluesky.client import BlueskyInterface
from leon.interfaces.twitter.client import TwitterInterface
from leon.interfaces.mastodon.client import MastodonInterface

# Setup rich logging
logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    datefmt="[%X]",
    handlers=[RichHandler(rich_tracebacks=True)],
)

logger = logging.getLogger("leon.main")


async def main():
    logger.info(f"Starting {settings.BOT_NAME}...")

    # Initialize all active interfaces
    interfaces = []

    # We always initialize discord for now if a token is present
    if settings.DISCORD_BOT_TOKEN:
        interfaces.append(DiscordInterface())

    # Other platforms are stubbed but ready to be added based on config
    if settings.BLUESKY_HANDLE:
        interfaces.append(BlueskyInterface())

    if settings.TWITTER_API_KEY:
        interfaces.append(TwitterInterface())

    if settings.MASTODON_ACCESS_TOKEN:
        interfaces.append(MastodonInterface())

    if not interfaces:
        logger.error("No valid platform credentials found in .env! Exiting.")
        return

    # Start all interfaces concurrently
    try:
        start_tasks = [interface.start() for interface in interfaces]
        await asyncio.gather(*start_tasks)

    except KeyboardInterrupt:
        logger.info("Keyboard interrupt received. Shutting down...")
    except Exception as e:
        logger.exception(f"Fatal error in main loop: {e}")
    finally:
        # Graceful shutdown
        logger.info("Stopping interfaces...")
        for interface in interfaces:
            await interface.stop()
        logger.info("Shutdown complete.")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass
