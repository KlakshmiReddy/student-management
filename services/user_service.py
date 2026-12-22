from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException

from models.user_model import UserModel
from schemas.user_schema import UserCreate
from core.security import hash_password
from schemas.user_schema import UserLogin
from core.security import verify_password, create_access_token
from datetime import datetime, timezone
from models.revoked_token_model import RevokedTokenModel
from core.security import decode_access_token, hash_token


def register_user(db: Session, user: UserCreate):

    existing_user = db.query(UserModel).filter(
        UserModel.email == user.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=409,
            detail="Email already registered"
        )

    new_user = UserModel(
        name=user.name,
        email=user.email,
        hashed_password=hash_password(user.password)
    )

    db.add(new_user)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Email already registered"
        )

    db.refresh(new_user)

    return new_user

def login_user(db: Session, user: UserLogin):

    existing_user = db.query(UserModel).filter(
        UserModel.email == user.email
    ).first()

    if not existing_user or not verify_password(
        user.password,
        existing_user.hashed_password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    access_token = create_access_token(
        {"sub": str(existing_user.user_id)}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }

def logout_user(db: Session, token: str):
    payload = decode_access_token(token)

    if payload is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )

    token_hash = hash_token(token)

    existing_token = db.query(RevokedTokenModel).filter(
        RevokedTokenModel.token_hash == token_hash
    ).first()

    if existing_token:
        return {"message": "Logged out successfully"}

    revoked_token = RevokedTokenModel(
        token_hash=token_hash,
        expires_at=datetime.fromtimestamp(
            payload["exp"], tz=timezone.utc
        )
    )

    db.add(revoked_token)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        if not db.query(RevokedTokenModel).filter_by(
            token_hash=token_hash
        ).first():
            raise

    return {"message": "Logged out successfully"}