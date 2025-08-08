import pytest
from fastapi.testclient import TestClient

def test_create_user(client: TestClient):
    """Teste de criação de usuário"""
    response = client.post(
        "/api/v1/users/",
        json={
            "username": "testuser",
            "email": "test@example.com",
            "password": "TestPass123"
        }
    )
    
    # Debug: imprimir detalhes do erro se falhar
    if response.status_code != 201:
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")
        print(f"Headers: {response.headers}")
    
    assert response.status_code == 201
    data = response.json()
    assert data["username"] == "testuser"
    assert data["email"] == "test@example.com"
    assert "id" in data

def test_login_user(client: TestClient):
    """Teste de login"""
    # Primeiro criar usuário
    create_response = client.post(
        "/api/v1/users/",
        json={
            "username": "testuser",
            "email": "test@example.com",
            "password": "TestPass123"
        }
    )
    
    # Debug: verificar se a criação foi bem-sucedida
    if create_response.status_code != 201:
        print(f"Create User Status: {create_response.status_code}")
        print(f"Create User Response: {create_response.text}")
    
    # Fazer login
    response = client.post(
        "/api/v1/token",
        data={"username": "testuser", "password": "TestPass123"}
    )
    
    # Debug: imprimir detalhes do erro se falhar
    if response.status_code != 200:
        print(f"Login Status Code: {response.status_code}")
        print(f"Login Response: {response.text}")
        print(f"Login Headers: {response.headers}")
    
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"