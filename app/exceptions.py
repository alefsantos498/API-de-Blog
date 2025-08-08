from fastapi import HTTPException, status

class BlogAPIException(HTTPException):
    """Base exception class for Blog API"""
    pass

class UserNotFoundException(BlogAPIException):
    def __init__(self, user_id: int = None, username: str = None):
        detail = f"Usuário não encontrado"
        if user_id:
            detail += f" (ID: {user_id})"
        if username:
            detail += f" (Username: {username})"
        super().__init__(status_code=status.HTTP_404_NOT_FOUND, detail=detail)

class PostNotFoundException(BlogAPIException):
    def __init__(self, post_id: int):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=f"Post não encontrado (ID: {post_id})"
        )

class UnauthorizedException(BlogAPIException):
    def __init__(self, detail: str = "Não autorizado"):
        super().__init__(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=detail,
            headers={"WWW-Authenticate": "Bearer"}
        )

class ForbiddenException(BlogAPIException):
    def __init__(self, detail: str = "Acesso negado"):
        super().__init__(status_code=status.HTTP_403_FORBIDDEN, detail=detail)

class ValidationException(BlogAPIException):
    def __init__(self, detail: str):
        super().__init__(status_code=status.HTTP_400_BAD_REQUEST, detail=detail)

class DuplicateResourceException(BlogAPIException):
    def __init__(self, resource: str, field: str, value: str):
        super().__init__(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"{resource} com {field} '{value}' já existe"
        )
