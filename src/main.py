"""
main.py - Entry point for the Polestar 3 diagnostic tool.
"""

import asyncio
from dotenv import load_dotenv
from connection import connect
from menu import main_menu


async def run() -> None:
    load_dotenv()
    api = await connect()
    if api:
        await main_menu(api)


if __name__ == "__main__":
    asyncio.run(run())
