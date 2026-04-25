"""
connection.py - Handles authentication and connection to the Polestar API.
"""

import os
from typing import Optional
from pypolestar import PolestarApi


async def connect(email: Optional[str] = None, password: Optional[str] = None) -> Optional[PolestarApi]:
    """
    Authenticate and connect to the Polestar API.

    Credentials are read from arguments, or from environment variables
    POLESTAR_EMAIL and POLESTAR_PASSWORD if not provided.

    Returns:
        An authenticated PolestarApi instance, or None on failure.
    """
    email = email or os.getenv("POLESTAR_EMAIL")
    password = password or os.getenv("POLESTAR_PASSWORD")

    if not email or not password:
        print("ERROR: Polestar credentials not found.")
        print("Set POLESTAR_EMAIL and POLESTAR_PASSWORD in your .env file or environment.")
        return None

    print("\nConnecting to Polestar API...")

    try:
        api = PolestarApi(username=email, password=password)
        await api.async_init()
        print("Connected.")
        return api

    except Exception as e:
        print(f"ERROR: Could not connect: {e}")
        return None
