from fastapi import Depends, HTTPException, Security, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt, JWTError
from typing import Dict, Any
from app.config import settings

security = HTTPBearer()

# Mock secret and algorithms for JWT validation (replace with real keys in production)
MOCK_SECRET_KEY = "mocksecretkey"
MOCK_ALGORITHM = "HS256"


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Security(security),
) -> Dict[str, Any]:
    """
    Mock Keycloak JWT validation dependency.
    Accepts Bearer token, verifies structure and returns dummy user info.
    Raises HTTP 401 if invalid or missing.
    """
    token = credentials.credentials
    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authorization token missing",
            headers={"WWW-Authenticate": "Bearer"},
        )
    try:
        # Mock decode - in production decode with Keycloak public keys
        payload = jwt.decode(token, MOCK_SECRET_KEY, algorithms=[MOCK_ALGORITHM])
        user = {
            "user_id": payload.get("sub", "anonymous"),
            "username": payload.get("preferred_username", "anonymous"),
            "roles": payload.get("roles", []),
        }
        return user
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )


def add_user_to_context(context: dict, user: dict) -> dict:
    """
    Helper function to add user info into GraphQL context.
    """
    context["user"] = user
    return context
