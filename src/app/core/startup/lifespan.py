"""The app's lifespan, which starts what it needs and closes its clients."""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

# fastforge:imports


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    # Clients connect on first use; `fastforge add` closes each one here on shutdown.
    # fastforge:startup

    yield
    # fastforge:shutdown
