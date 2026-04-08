from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated = "auto")

def hashing(password: str):
    return pwd_context.hash(password)

def verify(userpassword, hashedpassword):
    return pwd_context.verify(userpassword, hashedpassword)