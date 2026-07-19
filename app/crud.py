import json
from sqlalchemy.orm import Session

from app import models, schemas
from app.redis_client import redis_client


def create_user(db: Session, user: schemas.UserCreate):
    db_user = models.User(
        name=user.name,
        email=user.email,
        age=user.age
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user


def get_users(db: Session):
    return db.query(models.User).all()


def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()


def get_user(db: Session, user_id: int):

    cache_key = f"user:{user_id}"

    # Check Redis first
    cached_user = redis_client.get(cache_key)

    if cached_user:
        print("Cache Hit")
        return json.loads(cached_user)

    print("Cache Miss")

    # Fetch from PostgreSQL
    user = db.query(models.User).filter(
        models.User.id == user_id
    ).first()

    if user:
        redis_client.setex(
            cache_key,
            300,  # Cache expires in 5 minutes
            json.dumps({
                "id": user.id,
                "name": user.name,
                "email": user.email,
                "age": user.age
            })
        )

    return user


def update_user(db: Session, user_id: int, user: schemas.UserUpdate):

    db_user = db.query(models.User).filter(
        models.User.id == user_id
    ).first()

    if not db_user:
        return None

    db_user.name = user.name
    db_user.email = user.email
    db_user.age = user.age

    db.commit()
    db.refresh(db_user)

    # Remove old cache
    redis_client.delete(f"user:{user_id}")

    return db_user


def delete_user(db: Session, user_id: int):

    db_user = db.query(models.User).filter(
        models.User.id == user_id
    ).first()

    if not db_user:
        return None

    db.delete(db_user)
    db.commit()

    # Remove cache
    redis_client.delete(f"user:{user_id}")

    return db_user