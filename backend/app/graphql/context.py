# app/graphql/context.py
from typing import Dict, Any
from fastapi import Request
from app.database import get_db

async def get_graphql_context(request: Request) -> Dict[str, Any]:
    async with get_db() as db:
        return {"db": db, "request": request}