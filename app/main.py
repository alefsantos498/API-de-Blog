import os
from dotenv import load_dotenv
from contextlib import asynccontextmanager

# Carregar variáveis de ambiente ANTES de qualquer importação
load_dotenv()

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from .routes import router
from .middleware import MetricsMiddleware
from .logging_config import setup_logging
from .config import settings
from datetime import datetime

# Configurar logging
logger = setup_logging()

# Rate limiter
limiter = Limiter(key_func=get_remote_address)

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Gerenciar eventos de ciclo de vida da aplicação"""
    # Startup
    logger.info(f"🚀 Blog API iniciada - Ambiente: {settings.environment}")
    logger.info(f"📊 Nível de log: {settings.log_level}")
    logger.info(f"🔒 Rate limit: {settings.rate_limit_per_minute}/minuto")
    
    yield
    
    # Shutdown
    logger.info("🛑 Blog API encerrada")

# Configuração da aplicação
app = FastAPI(
    title="Blog API",
    description="API RESTful segura para um sistema de blog com autenticação JWT",
    version="2.2.0",
    docs_url="/docs" if settings.environment != "production" else None,
    redoc_url="/redoc" if settings.environment != "production" else None,
    openapi_url="/openapi.json" if settings.environment != "production" else None,
    lifespan=lifespan
)

# Adicionar middlewares
app.add_middleware(MetricsMiddleware)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# Middleware de segurança
app.add_middleware(
    TrustedHostMiddleware, 
    allowed_hosts=["localhost", "127.0.0.1", "*.localhost", "testserver"]
)

# Middleware CORS
allowed_origins = settings.allowed_origins.split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["*"],
)

# Incluir rotas
app.include_router(router, prefix="/api/v1")

@app.get("/")
@limiter.limit(f"{settings.rate_limit_per_minute}/minute")
def root(request: Request):
    """Endpoint raiz da API"""
    return {
        "message": "Blog API - FastAPI",
        "version": "2.2.0",
        "docs": "/docs" if settings.environment != "production" else "Documentação desabilitada em produção",
        "status": "online",
        "timestamp": datetime.utcnow().isoformat()
    }

@app.get("/health")
@limiter.limit(f"{settings.rate_limit_per_minute * 2}/minute")
def health_check(request: Request):
    """Endpoint de health check"""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "environment": settings.environment,
        "version": "2.2.0"
    }
