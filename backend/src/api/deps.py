from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from typing import Dict, Any
from backend.src.auth.jwt_handler import verify_token

security = HTTPBearer()


def get_current_user_id(credentials: HTTPAuthorizationCredentials = Depends(security)) -> str:
    """
    Extract and return the user ID from the JWT token in the Authorization header.
    
    Args:
        credentials: The HTTP authorization credentials from the request header
        
    Returns:
        str: The user ID extracted from the token
        
    Raises:
        HTTPException: If the token is invalid or the user_id is not found in the token
    """
    token = credentials.credentials
    payload = verify_token(token)
    
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    user_id = payload.get("sub")
    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials - no user ID in token",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    return user_id


def verify_user_id_match(route_user_id: str, token_user_id: str = Depends(get_current_user_id)) -> bool:
    """
    Verify that the user_id in the route matches the user_id in the JWT token.
    
    Args:
        route_user_id: The user_id from the API route path
        token_user_id: The user_id extracted from the JWT token (obtained via dependency)
        
    Returns:
        bool: True if the user IDs match, raises HTTPException if they don't match
        
    Raises:
        HTTPException: If the user_id in the route doesn't match the user_id in the token
    """
    if route_user_id != token_user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: User ID in token does not match user ID in request",
        )
    
    return True