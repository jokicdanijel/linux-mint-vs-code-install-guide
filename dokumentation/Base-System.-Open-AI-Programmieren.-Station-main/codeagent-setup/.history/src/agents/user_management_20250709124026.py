from fastapi import APIRouter, HTTPException, Depends, status
from fastapi.security import HTTPBasic, HTTPBasicCredentials

router = APIRouter()
security = HTTPBasic()

USERS = {
    "admin": "geheim123",
    "user": "passwort"
}

def authenticate(credentials: HTTPBasicCredentials = Depends(security)):
    correct_pw = USERS.get(credentials.username)
    if not correct_pw or credentials.password != correct_pw:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Falscher Benutzername oder Passwort",
            headers={"WWW-Authenticate": "Basic"},
        )
    return credentials.username

@router.get("/me")
def read_me(user: str = Depends(authenticate)):
    return {"user": user, "status": "eingeloggt"}
