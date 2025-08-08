import logging
from fastapi import Depends, HTTPException, status, Request
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from . import crud, models
from .security import verify_token

# Configuração de logging
logger = logging.getLogger(__name__)

# OAuth2 scheme
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(crud.get_db)):
    """Obtém usuário atual baseado no token JWT"""
    try:
        username = verify_token(token)
        user = crud.get_user_by_username(username, db)
        if user is None:
            logger.warning(f"Tentativa de acesso com usuário inexistente: {username}")
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Usuário não encontrado",
                headers={"WWW-Authenticate": "Bearer"},
            )
        logger.info(f"Usuário autenticado com sucesso: {username}")
        return user
    except HTTPException:
        logger.warning("Tentativa de acesso com token inválido")
        raise

def get_current_active_user(current_user: models.User = Depends(get_current_user)):
    """Verifica se o usuário está ativo"""
    if not current_user.is_active:
        logger.warning(f"Tentativa de acesso com usuário inativo: {current_user.username}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="Usuário inativo"
        )
    return current_user
