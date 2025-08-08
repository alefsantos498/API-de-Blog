import time
import logging
from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware
from typing import Callable
import uuid

logger = logging.getLogger(__name__)

class MetricsMiddleware(BaseHTTPMiddleware):
    """Middleware para coleta de métricas e logging de requests"""
    
    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        # Gerar ID único para o request
        request_id = str(uuid.uuid4())
        request.state.request_id = request_id
        
        # Timestamp de início
        start_time = time.time()
        
        # Log do request
        logger.info(
            "Request iniciado",
            extra={
                "request_id": request_id,
                "method": request.method,
                "url": str(request.url),
                "client_ip": request.client.host,
                "user_agent": request.headers.get("user-agent"),
                "endpoint": request.url.path
            }
        )
        
        # Processar request
        try:
            response = await call_next(request)
            
            # Calcular tempo de processamento
            process_time = time.time() - start_time
            
            # Log da resposta
            logger.info(
                "Request concluído",
                extra={
                    "request_id": request_id,
                    "status_code": response.status_code,
                    "process_time": round(process_time, 4),
                    "endpoint": request.url.path
                }
            )
            
            # Adicionar headers de resposta
            response.headers["X-Request-ID"] = request_id
            response.headers["X-Process-Time"] = str(round(process_time, 4))
            
            return response
            
        except Exception as e:
            process_time = time.time() - start_time
            
            logger.error(
                "Erro no processamento do request",
                extra={
                    "request_id": request_id,
                    "error": str(e),
                    "process_time": round(process_time, 4),
                    "endpoint": request.url.path
                },
                exc_info=True
            )
            
            raise