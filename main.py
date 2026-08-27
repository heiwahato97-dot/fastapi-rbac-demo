from fastapi import Depends, FastAPI, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer


app = FastAPI()

security = HTTPBearer()


users = {
    "alice-token": {
        "username": "alice",
        "role": "user"
    },
    "editor-token": {
        "username": "editor",
        "role": "editor"
    },
    "admin-token": {
        "username": "admin",
        "role": "admin"
    }
}


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    token = credentials.credentials

    user = users.get(token)

    if user is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid token."
        )

    return user

def require_admin(
    user: dict = Depends(get_current_user)
):
    if user["role"] != "admin":
        raise HTTPException(
            status_code=403,
            detail="Admin role required."
        )

    return user

def require_editor_or_admin(
    user: dict = Depends(get_current_user)
):
    if user["role"] not in ["editor", "admin"]:
        raise HTTPException(
            status_code=403,
            detail="Editor or admin role required."
        )

    return user

@app.get("/profile")
def profile(
    user: dict = Depends(get_current_user)
):
    return {
        "username": user["username"],
        "role": user["role"]
    }

@app.get("/admin")
def admin_page(
    user: dict = Depends(require_admin)
):
    return {
        "message": "Welcome to the admin area.",
        "username": user["username"],
        "role": user["role"]
    }

@app.get("/editor")
def editor_page(
    user: dict = Depends(require_editor_or_admin)
):
    return {
        "message": "Welcome to the editor area.",
        "username": user["username"],
        "role": user["role"]
    }