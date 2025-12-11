from typing import Union, Annotated

from fastapi import FastAPI, Depends
from pydantic import BaseModel

from app.core.config import Settings

from functools import lru_cache

app = FastAPI()

@lru_cache
def get_settings():
    return Settings()

@app.get("/")
async def read_root(settings: Annotated[Settings, Depends(get_settings)]):
    return {
            "app_name": settings.app_name,
            "creator_email": settings.creator_email,
            "creator_github": settings.creator_github
        }
