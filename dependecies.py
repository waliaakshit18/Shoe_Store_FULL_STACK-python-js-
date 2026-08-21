# Like SECURITY GUARDS
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from idk import get_db
from secure import decode_access_token
from model import User, RoleEnum

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")
# this does for protected endpoints, look for a bearer token in the Authorization header

# token: str = Depends(oauth2_scheme) extracts the token
# and below func checks, who is making request,decodes token

# WHO ARE U, handled by get_curr_user
# AUTH, chekcks whats allowed
def get_curr_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)) -> User:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    payload = decode_access_token(token)
    if payload is None:
        raise credentials_exception

    email = payload.get("sub") # email put in subject when creating token, meaning subject of token is emsil
    if email is None:
        raise credentials_exception

    user = db.query(User).filter(User.email == email).first() # here backend knowsrewuest is from which user
    if user is None:
        raise credentials_exception

    return user

# WHAT ARE U ALLOWED
# even though ROLE is put in JWT, this checks that role from DB not from token
def require_admin(current_user: User = Depends(get_curr_user)) -> User:
    if current_user.role != RoleEnum.admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin privileges required",
        )
    return current_user



# chain of request and why we need token
# Request
#    ↓
# Bearer Token
#    ↓
# get_curr_user()
#    ↓
# Who is this?
#    ↓
# User object
#    ↓
# require_admin()
#    ↓
# What role does this user have?
#    ↓
# admin?
#    ↓
# YES → allow
# NO  → 403 Forbidden



# Initially everyone registers as customers, so
# POST /products
#  ↓
# token
#  ↓
# get_curr_user()
#  ↓
# customer
#  ↓
# require_admin()
#  ↓
# 403
# Cant add products

# ADMIN
# login
#  ↓
# token
#  ↓
# POST /products
#  ↓
# get_curr_user()
#  ↓
# admin
#  ↓
# require_admin()
#  ↓
# allowed