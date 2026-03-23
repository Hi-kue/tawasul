import pycord
from pycord import ext
import logging
from typing import List

from leon.interfaces.base import BaseInterface
from leon.core.config import settings

logger = logging.getLogger(__name__)


class DiscordInterface(BaseInterface):
    """
    Discord implementation of the Leon interface.
    """

    def __init__(self):
        super().__init__("Discord")

        intents = pycord.Intents.all()
        self.client = commands.Bot(
            command_prefix=settings.BOT_PREFIX, help_command=None, intents=intents
        )

        # We define cogs relative to the new structure
        self.cogs_list: List[str] = [
            "leon.interfaces.pycord.cogs.fun.games",
            "leon.interfaces.pycord.cogs.fun.gameinfos",
            "leon.interfaces.pycord.cogs.fun.otherfuncommands",
            "leon.interfaces.pycord.cogs.info.info",
            "leon.interfaces.pycord.cogs.misc.misc",
            "leon.interfaces.pycord.cogs.newmember.newmember",
            "leon.interfaces.pycord.cogs.admin.admin",
        ]

        self._setup_events()

    def _setup_events(self):
        @self.client.event
        async def on_ready():
            await self.client.change_presence(
                status=pycord.Status.online,
                activity=pycord.Game(settings.BOT_DESCRIPTION),
            )

            for cog in self.cogs_list:
                try:
                    self.logger.info(f"Loading cog {cog}")
                    await self.client.load_extension(cog)
                except Exception as e:
                    exc = "{}: {}".format(type(e).__name__, e)
                    self.logger.error("Failed to load cog {}\n{}".format(cog, exc))
                else:
                    self.logger.info(f"Loaded cog {cog}")

            self.logger.info(f"{self.client.user} (Discord) is ready!")

    async def start(self) -> None:
        """Start the Discord bot"""
        if not settings.DISCORD_BOT_TOKEN:
            self.logger.error(
                "DISCORD_BOT_TOKEN is not set. Cannot start Discord interface."
            )
            return

        self.logger.info("Starting Discord interface...")
        try:
            # client.start() is the async version of client.run()
            await self.client.start(settings.DISCORD_BOT_TOKEN)
        except Exception as e:
            self.logger.error(f"Error starting Discord bot: {e}")

    async def stop(self) -> None:
        """Stop the Discord bot"""
        self.logger.info("Stopping Discord interface...")
        await self.client.close()

    async def send_message(self, content: str, target_id: str, **kwargs) -> None:
        """
        Send a message to a Discord channel or user.
        target_id should be a channel ID or user ID string.
        """
        try:
            target = self.client.get_channel(int(target_id)) or self.client.get_user(
                int(target_id)
            )
            if isinstance(
                target,
                (
                    pycord.TextChannel,
                    pycord.VoiceChannel,
                    pycord.Thread,
                    pycord.User,
                ),
            ):
                await target.send(content)
            else:
                self.logger.error(
                    f"Could not find target {target_id} or target cannot receive messages."
                )
        except Exception as e:
            self.logger.error(f"Failed to send message to {target_id}: {e}")
