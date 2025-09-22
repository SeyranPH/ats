from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from app.modules.user.model import User
from app.modules.user.schemas import UserCreate, UserLogin
from app.core.security import verify_password, create_access_token, hash_password

class UserService:
    @staticmethod
    async def create(db: AsyncSession, user_in: UserCreate) -> User:
        result = await db.execute(select(User).where(User.email == user_in.email))
        existing_user = result.scalars().first()
        if existing_user:
            raise ValueError("Email already registered")

        hashed_password = hash_password(user_in.password)
        new_user = User(email=user_in.email, hashed_password=hashed_password)
        db.add(new_user)
        await db.commit()
        await db.refresh(new_user)

        return new_user


    @staticmethod
    async def verify_user(db: AsyncSession, login_data: UserLogin) -> str:
        query = select(User).where(User.email == login_data.email)
        result = await db.execute(query)
        user = result.scalar_one_or_none()

        if not user or not verify_password(login_data.password, user.hashed_password):
            raise ValueError("Invalid email or password")

        return create_access_token({"sub": str(user.id)})
