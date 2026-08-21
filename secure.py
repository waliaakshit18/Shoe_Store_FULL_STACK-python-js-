from datetime import datetime, timedelta, timezone
from jose import jwt,JWTError
from passlib.context import CryptContext

SECRET_KEY = "secret-key"
Algo = "HS256"
expiry_time = 30

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
# depecrated, any old hashed password outdated will be updated next time user logs in

def hash_password(password:str) -> str:
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

def access_token(data:dict) -> str:

    to_encode=data.copy()
    expiry = datetime.now(timezone.utc) + timedelta(minutes=expiry_time)
    to_encode.update({"exp": expiry})

    return jwt.encode(to_encode, SECRET_KEY, algorithm=Algo)

def decode_access_token(token: str):
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[Algo])
    except JWTError:
        return None



