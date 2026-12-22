from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from config.database import get_db
from core.security import decode_access_token
from models.user_model import UserModel
from models.revoked_token_model import RevokedTokenModel
from core.security import hash_token


security = HTTPBearer(auto_error=False)


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):
    error = HTTPException(
        status_code=401,
        detail="Invalid or expired token",
        headers={"WWW-Authenticate": "Bearer"}
    )

    if credentials is None:
        raise error

    payload = decode_access_token(credentials.credentials)

    if payload is None:
        raise error

    token_hash = hash_token(credentials.credentials)

    revoked_token = db.query(RevokedTokenModel).filter(
        RevokedTokenModel.token_hash == token_hash
    ).first()

    if revoked_token:
        raise HTTPException(
            status_code=401,
            detail="Token has been revoked",
            headers={"WWW-Authenticate": "Bearer"}
        )

    try:
        user_id = int(payload["sub"])
    except (KeyError, ValueError, TypeError):
        raise error

    user = db.get(UserModel, user_id)

    if user is None:
        raise error

    return user