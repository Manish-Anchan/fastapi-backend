from fastapi import Depends, APIRouter, status, HTTPException, Response
from fastapi.security.oauth2 import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from ..database import get_db
from ..schemas import UserLogin, Token
from  ..import models
from ..utils import verify
from ..oauth2 import create_access_token

router = APIRouter(tags=['Authentication'])


@router.post("/login", response_model=Token)
def login(user_cred: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.email == user_cred.username).first()

    if not user:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Invalid Credentials")
    
    if not verify(user_cred.password, user. password):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Invalid Credentials")
    

    access_token = create_access_token(data = {"user_id" : user.id})
    
    return {"access_token": access_token, "token_type" : "bearer"}
    
