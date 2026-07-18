from fastapi import APIRouter
from app.models.user import UserRegister, UserLogin
from app.utils.security import hash_password, verify_password
from app.utils.jwt_handler import create_access_token
from app.database.connection import db

router = APIRouter(prefix="/auth", tags=["Authentication"])

users = db.users


@router.post("/register")
def register(user: UserRegister):

    if users.find_one({"email": user.email}):
        return {"message": "Email already exists"}

    hashed = hash_password(user.password)

    users.insert_one({
        "name": user.name,
        "email": user.email,
        "password": hashed
    })

    return {
        "message": "User Registered Successfully"
    }


@router.post("/login")
def login(user: UserLogin):

    db_user = users.find_one({"email": user.email})

    if not db_user:
        return {"message": "Invalid Email"}

    if not verify_password(
        user.password,
        db_user["password"]
    ):
        return {"message": "Invalid Password"}

    token = create_access_token(
        {"email": user.email}
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }