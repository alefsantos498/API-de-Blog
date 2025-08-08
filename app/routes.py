from datetime import timedelta
from typing import List
from fastapi import Depends, HTTPException, status, APIRouter
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from . import crud, schemas, models
from .auth import get_current_active_user
from .security import create_access_token, ACCESS_TOKEN_EXPIRE_MINUTES

router = APIRouter()

# Autenticação
@router.post("/token", response_model=schemas.Token)
def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(crud.get_db)):
    """Endpoint de login que retorna token JWT"""
    user = crud.authenticate_user(form_data.username, form_data.password, db)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Username ou senha incorretos",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}

# Usuários
@router.post("/users/", response_model=schemas.UserOut, status_code=status.HTTP_201_CREATED)
def create_user(user: schemas.UserCreate, db: Session = Depends(crud.get_db)):
    """Criar novo usuário"""
    return crud.create_user(user, db)

@router.get("/users/me", response_model=schemas.UserOut)
def read_users_me(current_user: models.User = Depends(get_current_active_user)):
    """Obter dados do usuário atual"""
    return current_user

@router.get("/users/{user_id}", response_model=schemas.UserOut)
def read_user(user_id: int, db: Session = Depends(crud.get_db)):
    """Buscar usuário por ID (público)"""
    db_user = crud.get_user(user_id, db)
    if db_user is None:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")
    return db_user

@router.get("/users/", response_model=List[schemas.UserOut])
def read_users(db: Session = Depends(crud.get_db), skip: int = 0, limit: int = 100):
    """Listar usuários (público)"""
    return crud.get_users(db)

@router.put("/users/me", response_model=schemas.UserOut)
def update_current_user(
    user: schemas.UserCreate, 
    current_user: models.User = Depends(get_current_active_user),
    db: Session = Depends(crud.get_db)
):
    """Atualizar dados do usuário atual"""
    db_user = crud.update_user(current_user.id, user, db)
    if db_user is None:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")
    return db_user

@router.delete("/users/me", response_model=schemas.UserOut)
def delete_current_user(
    current_user: models.User = Depends(get_current_active_user),
    db: Session = Depends(crud.get_db)
):
    """Deletar conta do usuário atual"""
    db_user = crud.delete_user(current_user.id, db)
    if db_user is None:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")
    return db_user

# Posts
@router.post("/posts/", response_model=schemas.PostOut, status_code=status.HTTP_201_CREATED)
def create_post(
    post: schemas.PostCreate, 
    current_user: models.User = Depends(get_current_active_user),
    db: Session = Depends(crud.get_db)
):
    """Criar novo post (requer autenticação)"""
    return crud.create_post(post, current_user.id, db)

@router.get("/posts/{post_id}", response_model=schemas.PostOut)
def read_post(post_id: int, db: Session = Depends(crud.get_db)):
    """Buscar post por ID (público)"""
    db_post = crud.get_post(post_id, db)
    if db_post is None:
        raise HTTPException(status_code=404, detail="Post não encontrado")
    return db_post

@router.get("/posts/", response_model=List[schemas.PostOut])
def read_posts(db: Session = Depends(crud.get_db), skip: int = 0, limit: int = 100):
    """Listar posts com paginação (público)"""
    return crud.get_posts(db, skip=skip, limit=limit)

@router.get("/posts/author/{author_id}", response_model=List[schemas.PostOut])
def read_posts_by_author(
    author_id: int, 
    db: Session = Depends(crud.get_db), 
    skip: int = 0, 
    limit: int = 100
):
    """Listar posts de um autor específico (público)"""
    return crud.get_posts_by_author(author_id, db, skip=skip, limit=limit)

@router.get("/posts/my/", response_model=List[schemas.PostOut])
def read_my_posts(
    current_user: models.User = Depends(get_current_active_user),
    db: Session = Depends(crud.get_db), 
    skip: int = 0, 
    limit: int = 100
):
    """Listar meus posts (requer autenticação)"""
    return crud.get_posts_by_author(current_user.id, db, skip=skip, limit=limit)

@router.put("/posts/{post_id}", response_model=schemas.PostOut)
def update_post(
    post_id: int, 
    post: schemas.PostUpdate, 
    current_user: models.User = Depends(get_current_active_user),
    db: Session = Depends(crud.get_db)
):
    """Atualizar post (apenas o autor pode editar)"""
    db_post = crud.update_post(post_id, post, current_user.id, db)
    if db_post is None:
        raise HTTPException(status_code=404, detail="Post não encontrado")
    return db_post

@router.delete("/posts/{post_id}", response_model=schemas.PostOut)
def delete_post(
    post_id: int, 
    current_user: models.User = Depends(get_current_active_user),
    db: Session = Depends(crud.get_db)
):
    """Deletar post (apenas o autor pode deletar)"""
    db_post = crud.delete_post(post_id, current_user.id, db)
    if db_post is None:
        raise HTTPException(status_code=404, detail="Post não encontrado")
    return db_post
