from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi.responses import JSONResponse

from src.db.redis import add_jti_to_blocklist

from .dependencies import (AccessTokenBearer, RoleChecker, get_current_user)
from src.errors import InvalidCredentials, InvalidToken

from .service import AuthService
from src.db.main import get_session
from .schemas import EmailModel, UserBooksModel, UserCreateModel, UserLoginModel, UserModel
from .utils import create_access_token, verify_password
from datetime import timedelta, datetime

auth_router = APIRouter()
auth_service = AuthService()
role_checker = RoleChecker(["admin", "user"])

REFRESH_TOKEN_EXPIRY = 60 * 24 * 2  # 2 days


@auth_router.post("/signup", response_model=UserModel, status_code=status.HTTP_201_CREATED)
async def create_user_account(
    user_data: UserCreateModel,
    session: AsyncSession = Depends(get_session),
):
    user_exists = await auth_service.user_exists(user_data.email, session)

    if user_exists:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User with this email already exists",
        )

    return await auth_service.create_user(user_data, session)


@auth_router.post("/login")
async def login_user(
    login_data: UserLoginModel,
    session: AsyncSession = Depends(get_session),
    
):
    email = login_data.email
    password = login_data.password

    user = await auth_service.get_user_by_email(email, session)

    if user:
        password_valid = verify_password(password, user.password_hash)

        if password_valid:
            access_token = create_access_token(
                user_data = {
                    "email": user.email,
                    "user_id": str(user.uid),
                    "role": user.role
                }
            )

        refresh_token = create_access_token(
            user_data = {"email" : user.email, "user_id": str(user.uid)},
            refresh=True,
            expires_delta=timedelta(minutes=REFRESH_TOKEN_EXPIRY)
        )

        return JSONResponse(
                    content={
                        "message": "Login successful",
                        "access_token": access_token,
                        "refresh_token": refresh_token,
                        "user": {"email": user.email, "uid": str(user.uid)},
                    }
                )
    raise InvalidCredentials()


@auth_router.post("/refresh")
async def refresh_access_token(token_details : dict = Depends(AccessTokenBearer())):
    expiry_timestamp = token_details["exp"]

    if datetime.fromtimestamp(expiry_timestamp) > datetime.now():
        new_access_token = create_access_token(user_data=token_details["user"])

        return JSONResponse(content={"access_token": new_access_token})
    
    raise InvalidToken

@auth_router.get("/me", response_model=UserBooksModel)
async def get_current_user(
    user=Depends(get_current_user), 
    _ : bool = Depends(role_checker)
):
    return user

@auth_router.get("/logout")
async def revoke_token(token_details: dict = Depends(AccessTokenBearer())):
    jti = token_details["jti"]

    await add_jti_to_blocklist(jti)

    return JSONResponse(
        content={"message": "Logged Out Successfully"}, status_code=status.HTTP_200_OK
    )


@auth_router.post("/send_mail")
async def send_mail(emails: EmailModel):
    emails = emails.addresses

    html = "<h1>Welcome to the app</h1>"
    subject = "Welcome to our app"

    # send_email.delay(emails, subject, html)

    return {"message": "Email sent successfully"}

