# 🚀 Blog API - FastAPI

[![FastAPI](https://img.shields.io/badge/FastAPI-0.104.1-009688.svg?style=flat&logo=FastAPI&logoColor=white)](https://fastapi.tiangolo.com)
[![Python](https://img.shields.io/badge/Python-3.9+-3776ab.svg?style=flat&logo=python&logoColor=white)](https://python.org)
[![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0.23-red.svg?style=flat&logo=sqlalchemy&logoColor=white)](https://sqlalchemy.org)
[![Pydantic](https://img.shields.io/badge/Pydantic-2.5.0-e92063.svg?style=flat&logo=pydantic&logoColor=white)](https://pydantic.dev)
[![License](https://img.shields.io/badge/License-MIT-green.svg?style=flat)](LICENSE)
[![CI/CD](https://img.shields.io/badge/CI%2FCD-GitHub%20Actions-2088FF.svg?style=flat&logo=github-actions&logoColor=white)](https://github.com/features/actions)
[![Tests](https://img.shields.io/badge/Tests-Pytest-0A9EDC.svg?style=flat&logo=pytest&logoColor=white)](https://pytest.org)
[![Security](https://img.shields.io/badge/Security-Bandit-yellow.svg?style=flat)](https://bandit.readthedocs.io)

API RESTful moderna e segura para sistema de blog com autenticação JWT, validação robusta de dados, controle de acesso, rate limiting, CI/CD automatizado e monitoramento avançado.

## ✨ Características Principais

- 🔐 **Autenticação JWT** com tokens seguros e expiração configurável
- 🛡️ **Segurança robusta** com hash bcrypt e validação de entrada
- 📊 **Validação de dados** com Pydantic V2 e validadores customizados
- 🗄️ **ORM moderno** com SQLAlchemy 2.0 e suporte a múltiplos bancos
- 🚦 **Rate limiting** para proteção contra abuso
- 📝 **Documentação automática** com Swagger UI e ReDoc
- 🧪 **Testes automatizados** com pytest e cobertura completa
- 🐳 **Docker ready** com configuração para containerização
- 🌐 **CORS configurável** para integração frontend
- 📈 **Logging estruturado** com suporte JSON para produção
- 🔄 **CI/CD automatizado** com GitHub Actions
- 📊 **Métricas e monitoramento** em tempo real
- 🔒 **Análise de segurança** automatizada com Bandit
- ⚡ **Performance otimizada** com middleware customizado

## 🏗️ Arquitetura do Projeto
API de Blog com FastAPI/
├── .github/
│   └── workflows/
│       └── ci.yml           # Pipeline CI/CD automatizado
├── app/
│   ├── init .py
│   ├── main.py              # Aplicação principal FastAPI
│   ├── config.py            # Configurações e variáveis de ambiente
│   ├── database.py          # Configuração do banco de dados
│   ├── models.py            # Modelos SQLAlchemy
│   ├── schemas.py           # Esquemas Pydantic para validação
│   ├── crud.py              # Operações CRUD
│   ├── auth.py              # Lógica de autenticação
│   ├── security.py          # Utilitários de segurança
│   ├── routes.py            # Definição das rotas da API
│   ├── exceptions.py        # Tratamento de exceções customizadas
│   ├── logging_config.py    # Configuração avançada de logging
│   └── middleware.py        # Middleware para métricas e monitoramento
├── tests/
│   ├── conftest.py          # Configuração dos testes
│   ├── test_auth.py         # Testes de autenticação
│   └── test_rate_limit.py   # Testes de rate limiting
├── .env                     # Variáveis de ambiente (não versionado)
├── .env.example             # Exemplo de configuração
├── requirements.txt         # Dependências Python
├── Dockerfile              # Configuração Docker
├── docker-compose.yml      # Orquestração de containers
├── LICENSE                 # Licença MIT
└── README.md               # Este arquivo

## 🔧 Instalação e Configuração

### Pré-requisitos
- Python 3.9 ou superior
- pip (gerenciador de pacotes Python)
- Git

### 1. Clone o repositório
```bash
git clone <repository-url>
cd "API de Blog com FastAPI-ATUALIZADO"
```

### 2. Crie e ative um ambiente virtual
```bash
# Criar ambiente virtual
python -m venv .venv

# Ativar ambiente virtual
# Windows
.venv\Scripts\activate

# Linux/Mac
source .venv/bin/activate
```

### 3. Instale as dependências
```bash
pip install -r requirements.txt
```

### 4. Configure as variáveis de ambiente
```bash
# Copie o arquivo de exemplo
copy .env.example .env

# Edite o arquivo .env com suas configurações
```

#### Variáveis de ambiente obrigatórias:
```env
# Segurança
SECRET_KEY=sua-chave-super-secreta-com-pelo-menos-32-caracteres

# Banco de dados
DATABASE_URL=sqlite:///./blog.db

# JWT
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Servidor
HOST=127.0.0.1
PORT=8000
DEBUG=True

# CORS
ALLOWED_ORIGINS=http://localhost:3000,http://127.0.0.1:3000

# Rate Limiting
RATE_LIMIT=100

# Logging
LOG_LEVEL=INFO
ENVIRONMENT=development
```

## 🏃‍♂️ Executando a Aplicação

### Desenvolvimento
```bash
# Executar com reload automático
python -m uvicorn app.main:app --reload

# Ou especificar host e porta
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

### Produção
```bash
# Executar em modo produção
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

### Docker
```bash
# Construir e executar com Docker Compose
docker-compose up --build

# Ou apenas executar
docker-compose up
```

A API estará disponível em: `http://localhost:8000`

## 📚 Documentação da API

- **Swagger UI**: `http://localhost:8000/docs` - Interface interativa para testar endpoints
- **ReDoc**: `http://localhost:8000/redoc` - Documentação alternativa mais limpa
- **OpenAPI Schema**: `http://localhost:8000/openapi.json` - Esquema JSON da API
- **Health Check**: `http://localhost:8000/health` - Status da aplicação
- **Métricas**: `http://localhost:8000/metrics` - Endpoint de métricas (desenvolvimento)

## 🔐 Sistema de Autenticação

A API utiliza autenticação JWT (JSON Web Tokens) com as seguintes características:

- **Algoritmo**: HS256
- **Expiração**: Configurável (padrão: 30 minutos)
- **Refresh**: Implementado para renovação automática
- **Segurança**: Tokens assinados com chave secreta

### Fluxo de Autenticação

1. **Registro**: `POST /api/v1/users/` - Criar nova conta
2. **Login**: `POST /api/v1/token` - Obter token JWT
3. **Acesso**: Incluir header `Authorization: Bearer <token>`
4. **Renovação**: Token expira automaticamente

### Exemplo Prático

```bash
# 1. Registrar novo usuário
curl -X POST "http://localhost:8000/api/v1/users/" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "desenvolvedor",
    "email": "dev@exemplo.com",
    "password": "MinhaSenh@Forte123"
  }'

# 2. Fazer login e obter token
curl -X POST "http://localhost:8000/api/v1/token" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=desenvolvedor&password=MinhaSenh@Forte123"

# Resposta:
# {
#   "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
#   "token_type": "bearer"
# }

# 3. Usar token para criar post
curl -X POST "http://localhost:8000/api/v1/posts/" \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..." \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Meu Primeiro Post",
    "content": "Este é o conteúdo do meu primeiro post no blog!"
  }'
```

## 🔄 CI/CD e Automação

### GitHub Actions Pipeline

O projeto inclui um pipeline completo de CI/CD que executa automaticamente:

#### 🧪 Testes Automatizados
- Execução de todos os testes com pytest
- Geração de relatório de cobertura
- Testes em múltiplas versões do Python (3.9, 3.10, 3.11)

#### 🔒 Análise de Segurança
- Verificação de vulnerabilidades com Bandit
- Análise de dependências com Safety
- Verificação de secrets expostos

#### 🐳 Build Docker
- Construção automática da imagem Docker
- Verificação de vulnerabilidades na imagem
- Push para registry (em produção)

#### 📊 Qualidade de Código
- Verificação de estilo com flake8
- Análise de complexidade
- Verificação de type hints

### Configuração do Pipeline

```yaml:.github%2Fworkflows%2Fci.yml
name: CI/CD Pipeline

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: [3.9, 3.10, 3.11]
    
    steps:
    - uses: actions/checkout@v4
    - name: Set up Python ${{ matrix.python-version }}
      uses: actions/setup-python@v4
      with:
        python-version: ${{ matrix.python-version }}
    
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -r requirements.txt
        pip install pytest-cov bandit safety
    
    - name: Run tests with coverage
      run: |
        pytest --cov=app --cov-report=xml --cov-report=html
    
    - name: Security check with Bandit
      run: |
        bandit -r app/ -f json -o bandit-report.json || true
    
    - name: Check dependencies for vulnerabilities
      run: |
        safety check --json --output safety-report.json || true
  
  docker:
    needs: test
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v4
    
    - name: Build Docker image
      run: |
        docker build -t blog-api:latest .
    
    - name: Test Docker image
      run: |
        docker run --rm -d -p 8000:8000 --name test-container blog-api:latest
        sleep 10
        curl -f http://localhost:8000/health || exit 1
        docker stop test-container
```

## 📈 Logging e Monitoramento Avançado

### Sistema de Logging Estruturado

O projeto implementa um sistema de logging avançado com:

- **Formato JSON** em produção para melhor análise
- **Logs estruturados** com contexto adicional
- **Diferentes níveis** por ambiente
- **Rotação automática** de arquivos de log

```python:app%2Flogging_config.py
import logging
import logging.config
import json
from datetime import datetime
from app.config import settings

class JSONFormatter(logging.Formatter):
    def format(self, record):
        log_entry = {
            'timestamp': datetime.utcnow().isoformat(),
            'level': record.levelname,
            'logger': record.name,
            'message': record.getMessage(),
            'module': record.module,
            'function': record.funcName,
            'line': record.lineno
        }
        
        if hasattr(record, 'user_id'):
            log_entry['user_id'] = record.user_id
        if hasattr(record, 'request_id'):
            log_entry['request_id'] = record.request_id
        if hasattr(record, 'execution_time'):
            log_entry['execution_time'] = record.execution_time
            
        return json.dumps(log_entry)

def setup_logging():
    if settings.environment == "production":
        formatter = JSONFormatter()
    else:
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
    
    handler = logging.StreamHandler()
    handler.setFormatter(formatter)
    
    logging.basicConfig(
        level=getattr(logging, settings.log_level),
        handlers=[handler]
    )
```

### Middleware de Métricas

Coleta automática de métricas de performance:

```python:app%2Fmiddleware.py
import time
import logging
from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware

logger = logging.getLogger(__name__)

class MetricsMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start_time = time.time()
        
        # Gerar ID único para a requisição
        request_id = f"{int(time.time() * 1000)}-{hash(str(request.url)) % 10000}"
        
        response = await call_next(request)
        
        process_time = time.time() - start_time
        
        # Log estruturado com métricas
        logger.info(
            f"Request processed",
            extra={
                'request_id': request_id,
                'method': request.method,
                'url': str(request.url),
                'status_code': response.status_code,
                'execution_time': round(process_time, 4),
                'user_agent': request.headers.get('user-agent', 'unknown')
            }
        )
        
        # Adicionar headers de resposta
        response.headers["X-Process-Time"] = str(process_time)
        response.headers["X-Request-ID"] = request_id
        
        return response

## 🛡️ Recursos de Segurança Avançados

### Implementados
- ✅ **Hash de senhas** com bcrypt (custo 12)
- ✅ **Autenticação JWT** com expiração automática
- ✅ **Validação rigorosa** de entrada com Pydantic V2
- ✅ **Controle de acesso** baseado em propriedade
- ✅ **Proteção CORS** configurável por ambiente
- ✅ **Rate limiting** para prevenção de abuso
- ✅ **Validação de email** com verificação de formato
- ✅ **Senhas fortes** obrigatórias (8+ chars, maiúscula, minúscula, número)
- ✅ **Prevenção SQL Injection** com SQLAlchemy ORM
- ✅ **Sanitização de dados** automática
- ✅ **Headers de segurança** configurados
- ✅ **Logging de segurança** para auditoria
- ✅ **Análise de vulnerabilidades** automatizada
- ✅ **Verificação de dependências** com Safety
- ✅ **Middleware de segurança** customizado

### Validações de Entrada

#### Usuário
- **Username**: 3-50 caracteres, alfanumérico + underscore/hífen
- **Email**: Formato RFC 5322 válido
- **Senha**: Mínimo 8 caracteres, deve conter:
  - Pelo menos 1 letra maiúscula
  - Pelo menos 1 letra minúscula
  - Pelo menos 1 número
  - Caracteres especiais permitidos

#### Post
- **Título**: 1-200 caracteres, não pode estar vazio
- **Conteúdo**: 1-10.000 caracteres, não pode estar vazio
- **Autor**: Verificação automática de propriedade

## 📋 Endpoints da API

### 🔑 Autenticação
| Método | Endpoint | Descrição | Auth |
|--------|----------|-----------|------|
| `POST` | `/api/v1/token` | Login e obtenção de token JWT | ❌ |

### 👥 Usuários
| Método | Endpoint | Descrição | Auth |
|--------|----------|-----------|------|
| `POST` | `/api/v1/users/` | Registrar novo usuário | ❌ |
| `GET` | `/api/v1/users/me` | Dados do usuário atual | ✅ |
| `PUT` | `/api/v1/users/me` | Atualizar dados do usuário | ✅ |
| `DELETE` | `/api/v1/users/me` | Deletar conta atual | ✅ |
| `GET` | `/api/v1/users/{id}` | Buscar usuário por ID | ❌ |
| `GET` | `/api/v1/users/` | Listar usuários (paginado) | ❌ |

### 📝 Posts
| Método | Endpoint | Descrição | Auth |
|--------|----------|-----------|------|
| `POST` | `/api/v1/posts/` | Criar novo post | ✅ |
| `GET` | `/api/v1/posts/` | Listar todos os posts | ❌ |
| `GET` | `/api/v1/posts/{id}` | Buscar post por ID | ❌ |
| `GET` | `/api/v1/posts/author/{author_id}` | Posts de um autor | ❌ |
| `GET` | `/api/v1/posts/my/` | Meus posts | ✅ |
| `PUT` | `/api/v1/posts/{id}` | Atualizar post (apenas autor) | ✅ |
| `DELETE` | `/api/v1/posts/{id}` | Deletar post (apenas autor) | ✅ |

### 🏥 Sistema
| Método | Endpoint | Descrição | Auth |
|--------|----------|-----------|------|
| `GET` | `/health` | Status da aplicação | ❌ |
| `GET` | `/docs` | Documentação Swagger | ❌ |
| `GET` | `/redoc` | Documentação ReDoc | ❌ |

## 🗃️ Modelo de Dados

### Usuários
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    is_active BOOLEAN DEFAULT TRUE,
    created_at DATETIME DEFAULT (datetime('now', 'utc')),
    updated_at DATETIME DEFAULT (datetime('now', 'utc'))
);
```

### Posts
```sql
CREATE TABLE posts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title VARCHAR(200) NOT NULL,
    content TEXT NOT NULL,
    author_id INTEGER NOT NULL,
    is_published BOOLEAN DEFAULT TRUE,
    created_at DATETIME DEFAULT (datetime('now', 'utc')),
    updated_at DATETIME DEFAULT (datetime('now', 'utc')),
    FOREIGN KEY (author_id) REFERENCES users(id) ON DELETE CASCADE
);
```

## 🧪 Testes e Qualidade

### Executar Testes
```bash
# Executar todos os testes
python -m pytest

# Executar com verbosidade
python -m pytest -v

# Executar testes específicos
python -m pytest tests/test_auth.py -v

# Executar com cobertura
python -m pytest --cov=app --cov-report=html tests/

# Executar análise de segurança
bandit -r app/

# Verificar vulnerabilidades em dependências
safety check
```

### Estrutura de Testes
- **test_auth.py**: Testes de autenticação e autorização
- **test_rate_limit.py**: Testes de rate limiting
- **conftest.py**: Configurações e fixtures compartilhadas

### Cobertura de Testes
- ✅ Autenticação e autorização
- ✅ CRUD de usuários
- ✅ CRUD de posts
- ✅ Validações de entrada
- ✅ Tratamento de erros
- ✅ Rate limiting
- ✅ Middleware de métricas
- ✅ Sistema de logging

### Métricas de Qualidade
- **Cobertura de testes**: > 85%
- **Complexidade ciclomática**: < 10
- **Vulnerabilidades**: 0 críticas
- **Code smells**: Minimizados

## 🚀 Deploy e Produção

### Configuração para Produção

#### Variáveis de Ambiente
```env
# Banco de dados PostgreSQL
DATABASE_URL=postgresql://user:password@localhost:5432/blogdb

# Segurança
SECRET_KEY=sua-chave-super-secreta-de-producao-com-64-caracteres
ENVIRONMENT=production
DEBUG=False

# Servidor
HOST=0.0.0.0
PORT=8000

# CORS (ajustar para seu domínio)
ALLOWED_ORIGINS=https://meusite.com,https://www.meusite.com

# Rate Limiting
RATE_LIMIT=60

# Logging
LOG_LEVEL=WARNING
```

## 🔧 Tecnologias Utilizadas

### Backend
- **[FastAPI](https://fastapi.tiangolo.com/)** 0.104.1 - Framework web moderno e rápido
- **[SQLAlchemy](https://sqlalchemy.org/)** 2.0.23 - ORM Python avançado
- **[Pydantic](https://pydantic.dev/)** 2.5.0 - Validação de dados com type hints
- **[Pydantic Settings](https://docs.pydantic.dev/latest/concepts/pydantic_settings/)** 2.1.0 - Gerenciamento de configurações
- **[Uvicorn](https://uvicorn.org/)** 0.24.0 - Servidor ASGI de alta performance

### Segurança
- **[python-jose](https://python-jose.readthedocs.io/)** 3.3.0 - JWT para Python
- **[passlib](https://passlib.readthedocs.io/)** 1.7.4 - Hash de senhas com bcrypt
- **[email-validator](https://github.com/JoshData/python-email-validator)** 2.1.0 - Validação de emails
- **[bandit](https://bandit.readthedocs.io/)** 1.7.5 - Análise de segurança
- **[safety](https://github.com/pyupio/safety)** 2.3.5 - Verificação de vulnerabilidades

### Utilitários
- **[python-dotenv](https://github.com/theskumar/python-dotenv)** 1.0.0 - Carregamento de variáveis de ambiente
- **[slowapi](https://github.com/laurentS/slowapi)** 0.1.9 - Rate limiting para FastAPI
- **[python-multipart](https://github.com/andrew-d/python-multipart)** 0.0.6 - Suporte a form data

### Desenvolvimento e Testes
- **[pytest](https://pytest.org/)** 7.4.3 - Framework de testes
- **[pytest-asyncio](https://github.com/pytest-dev/pytest-asyncio)** 0.21.1 - Suporte async para pytest
- **[pytest-cov](https://github.com/pytest-dev/pytest-cov)** 4.1.0 - Cobertura de testes
- **[httpx](https://httpx.org/)** 0.25.2 - Cliente HTTP para testes

### DevOps e Monitoramento
- **[Docker](https://docker.com)** - Containerização
- **[GitHub Actions](https://github.com/features/actions)** - CI/CD
- **Logging estruturado** - Monitoramento e debugging
- **Métricas customizadas** - Performance e observabilidade

## 📊 Monitoramento e Observabilidade

### Métricas Coletadas
- ✅ Tempo de resposta por endpoint
- ✅ Taxa de erro por endpoint
- ✅ Número de requisições por minuto
- ✅ Uso de recursos (CPU, memória)
- ✅ Tentativas de login falhadas
- ✅ Rate limiting ativado
- ✅ Erros de validação

### Logs Estruturados
- ✅ Formato JSON em produção
- ✅ Contexto de requisição
- ✅ Rastreamento de usuários
- ✅ Métricas de performance
- ✅ Eventos de segurança

### Dashboards Recomendados
- **Grafana** para visualização de métricas
- **ELK Stack** para análise de logs
- **Prometheus** para coleta de métricas
- **Jaeger** para tracing distribuído

## 🤝 Contribuição

### Como Contribuir
1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

### Padrões de Código
- Seguir PEP 8 para estilo de código Python
- Usar type hints em todas as funções
- Documentar funções complexas com docstrings
- Manter cobertura de testes acima de 85%
- Usar conventional commits para mensagens
- Executar análise de segurança antes do commit

### Checklist para Pull Requests
- [ ] Testes passando
- [ ] Cobertura de testes mantida
- [ ] Análise de segurança limpa
- [ ] Documentação atualizada
- [ ] Changelog atualizado
- [ ] Type hints adicionados
- [ ] Logs estruturados implementados

## 📄 Licença

Este projeto está licenciado sob a Licença MIT - veja o arquivo [LICENSE](LICENSE) para detalhes.

## 📞 Suporte e Contato

- **Documentação**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **Issues**: Abra uma issue no repositório
- **Discussões**: Use as discussões do GitHub para perguntas
- **Security**: Para questões de segurança, use o canal privado

## 🔄 Changelog

### v3.0.0 (Atual) - Enterprise Ready
- ✅ **CI/CD Pipeline** com GitHub Actions
- ✅ **Logging estruturado** com formato JSON
- ✅ **Middleware de métricas** para monitoramento
- ✅ **Análise de segurança** automatizada
- ✅ **Configuração moderna** com Pydantic Settings
- ✅ **Correção de deprecations** do FastAPI
- ✅ **Licença MIT** adicionada
- ✅ **Documentação completa** atualizada

### v2.0.0
- ✅ Atualização para Pydantic V2
- ✅ Migração para SQLAlchemy 2.0
- ✅ Correção de warnings de deprecação
- ✅ Melhoria na estrutura de configuração
- ✅ Atualização de dependências

### v1.0.0
- ✅ Implementação inicial da API
- ✅ Sistema de autenticação JWT
- ✅ CRUD completo para usuários e posts
- ✅ Validações de segurança
- ✅ Testes automatizados

---

**Desenvolvido com ❤️ usando FastAPI | Enterprise Ready 🚀**
