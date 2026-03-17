from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from jose import jwt
import datetime

SECRET_KEY = "secretkey"
ALGORITHM = "HS256"
TOKEN_EXPIRE_MINUTES = 60
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/token")

fake_users = {
    "admin": {
        "username": "admin",
        "password": "admin123",
        "role": "ADMIN"
    },
    "user": {
        "username": "user",
        "password": "user123",
        "role": "USER"
    }
}


def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.datetime.now(datetime.UTC) + datetime.timedelta(minutes=TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


def get_current_user(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("sub")
        role = payload.get("role")
        if username is None:
            raise HTTPException(status_code=401, detail="Token inválido")

        return {"username": username, "role": role}
    except:
        raise HTTPException(status_code=401, detail="Token inválido")


def get_admin_user(user = Depends(get_current_user)):
    if user["role"] != "ADMIN":
        raise HTTPException(status_code=403, detail="Sem permissão")

    return user