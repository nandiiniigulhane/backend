from models.user import User

from core.security import hash_password, verify_password


async def register_user(email: str, password: str) -> User | None:
    existing_user = await User.find_one(User.email == email)
    if existing_user:
        return None

    user = User(email=email, password=hash_password(password))
    await user.insert()
    return user


async def authenticate_user(email: str, password: str) -> User | None:
    user = await User.find_one(User.email == email)

    if not user:
        return None

    if not verify_password(password, user.password):
        return None

    return user
