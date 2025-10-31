from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from .database import SessionLocal, init_db
from .models import User
from passlib.context import CryptContext

app = FastAPI(title="LUDO Game Backend", version="1.0.0")
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Pydantic models for request/response
class UserRegister(BaseModel):
    username: str
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

class LoginResponse(BaseModel):
    success: bool
    message: str = ""

class RegisterResponse(BaseModel):
    success: bool
    message: str = ""

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.on_event("startup")
def startup_event():
    init_db()

@app.post("/register", response_model=RegisterResponse)
def register_user(user_data: UserRegister, db: Session = Depends(get_db)):
    """Registrar un nuevo usuario"""
    # Verificar si el usuario ya existe
    existing_user = db.query(User).filter(User.username == user_data.username).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="El usuario ya existe")

    # Crear nuevo usuario
    hashed = pwd_context.hash(user_data.password)
    user = User(username=user_data.username, hashed_password=hashed)
    db.add(user)
    db.commit()
    db.refresh(user)

    return RegisterResponse(success=True, message="Usuario registrado exitosamente")

@app.post("/login", response_model=LoginResponse)
def login_user(user_data: UserLogin, db: Session = Depends(get_db)):
    """Iniciar sesión de usuario"""
    # Buscar usuario
    user = db.query(User).filter(User.username == user_data.username).first()
    if not user:
        return LoginResponse(success=False, message="Usuario o contraseña incorrectos")

    # Verificar contraseña
    if not pwd_context.verify(user_data.password, user.hashed_password):
        return LoginResponse(success=False, message="Usuario o contraseña incorrectos")

    return LoginResponse(success=True, message=f"Bienvenido {user_data.username}")

@app.get("/ranking")
def get_ranking(db: Session = Depends(get_db)):
    """Obtener ranking de usuarios"""
    users = db.query(User).order_by(User.score.desc()).limit(10).all()
    return [{"username": user.username, "score": user.score} for user in users]

@app.get("/")
def root():
    """Endpoint raíz"""
    return {"message": "LUDO Game Backend API", "version": "1.0.0"}
