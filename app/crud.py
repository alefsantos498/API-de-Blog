from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from . import models, schemas, database
from .security import get_password_hash, verify_password

# Dependência para obter sessão do banco
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

# CRUD Usuário

def get_user_by_username(username: str, db: Session):
    """Busca usuário por username"""
    return db.query(models.User).filter(models.User.username == username).first()

def get_user_by_email(email: str, db: Session):
    """Busca usuário por email"""
    return db.query(models.User).filter(models.User.email == email).first()

def authenticate_user(username: str, password: str, db: Session):
    """Autentica usuário"""
    user = get_user_by_username(username, db)
    if not user:
        return False
    if not verify_password(password, user.password):
        return False
    return user

def create_user(user: schemas.UserCreate, db: Session):
    """Cria novo usuário com senha hasheada"""
    # Verifica se username já existe
    if get_user_by_username(user.username, db):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username já está em uso"
        )
    
    # Verifica se email já existe
    if get_user_by_email(user.email, db):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email já está em uso"
        )
    
    try:
        # Hash da senha
        hashed_password = get_password_hash(user.password)
        
        db_user = models.User(
            username=user.username,
            email=user.email,
            password=hashed_password
        )
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Erro ao criar usuário - dados duplicados"
        )

def get_user(user_id: int, db: Session):
    return db.query(models.User).filter(models.User.id == user_id).first()

def get_users(db: Session):
    return db.query(models.User).all()

def update_user(user_id: int, user: schemas.UserCreate, db: Session):
    """Atualiza usuário com validações de segurança"""
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if not db_user:
        return None
    
    # Verifica se novo username já existe (se diferente do atual)
    if user.username != db_user.username and get_user_by_username(user.username, db):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username já está em uso"
        )
    
    # Verifica se novo email já existe (se diferente do atual)
    if user.email != db_user.email and get_user_by_email(user.email, db):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email já está em uso"
        )
    
    try:
        db_user.username = user.username
        db_user.email = user.email
        # Hash da nova senha
        db_user.password = get_password_hash(user.password)
        db.commit()
        db.refresh(db_user)
        return db_user
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Erro ao atualizar usuário"
        )

def delete_user(user_id: int, db: Session):
    """Deleta usuário e seus posts relacionados"""
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if not db_user:
        return None
    
    try:
        db.delete(db_user)
        db.commit()
        return db_user
    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Erro ao deletar usuário"
        )

# CRUD Post

def create_post(post: schemas.PostCreate, author_id: int, db: Session):
    """Cria novo post com validações"""
    # Verifica se o autor existe
    author = get_user(author_id, db)
    if not author:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Autor não encontrado"
        )
    
    try:
        db_post = models.Post(
            title=post.title,
            content=post.content,
            author_id=author_id
        )
        db.add(db_post)
        db.commit()
        db.refresh(db_post)
        return db_post
    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Erro ao criar post"
        )

def get_post(post_id: int, db: Session):
    """Busca post por ID"""
    return db.query(models.Post).filter(
        models.Post.id == post_id,
        models.Post.is_published == True
    ).first()

def get_posts(db: Session, skip: int = 0, limit: int = 100):
    """Lista posts publicados com paginação"""
    return db.query(models.Post).filter(
        models.Post.is_published == True
    ).offset(skip).limit(limit).all()

def get_posts_by_author(author_id: int, db: Session, skip: int = 0, limit: int = 100):
    """Lista posts de um autor específico"""
    return db.query(models.Post).filter(
        models.Post.author_id == author_id,
        models.Post.is_published == True
    ).offset(skip).limit(limit).all()

def update_post(post_id: int, post: schemas.PostUpdate, current_user_id: int, db: Session):
    """Atualiza post com verificação de autorização"""
    db_post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if not db_post:
        return None
    
    # Verifica se o usuário é o autor do post
    if db_post.author_id != current_user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Você só pode editar seus próprios posts"
        )
    
    try:
        # Atualiza apenas os campos fornecidos
        if post.title is not None:
            db_post.title = post.title
        if post.content is not None:
            db_post.content = post.content
        
        db.commit()
        db.refresh(db_post)
        return db_post
    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Erro ao atualizar post"
        )

def delete_post(post_id: int, current_user_id: int, db: Session):
    """Deleta post com verificação de autorização"""
    db_post = db.query(models.Post).filter(models.Post.id == post_id).first()
    if not db_post:
        return None
    
    # Verifica se o usuário é o autor do post
    if db_post.author_id != current_user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Você só pode deletar seus próprios posts"
        )
    
    try:
        db.delete(db_post)
        db.commit()
        return db_post
    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Erro ao deletar post"
        )
