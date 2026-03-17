from fastapi import APIRouter, HTTPException, Depends
from app.security.auth import create_access_token, fake_users
from fastapi.security import OAuth2PasswordRequestForm

router = APIRouter(prefix="/auth", tags=["Auth"])




@router.post("/token")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    print(f"token_rout_data: {form_data}")
    user = fake_users.get(form_data.username)
    if not user or user["password"] != form_data.password:
        raise HTTPException(status_code=401, detail="Credenciais inválidas")

    token = create_access_token({
        "sub": user["username"],
        "role": user["role"]
    })
    return {
        "access_token": token,
        "token_type": "bearer"
    }