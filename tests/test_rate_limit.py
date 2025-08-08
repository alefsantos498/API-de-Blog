import time

import httpx

url = "http://localhost:8000/"

print("Testando rate limiting...")
for i in range(15):
    try:
        response = httpx.get(url)
        print(f"Requisição {i+1}: Status {response.status_code}")
        if response.status_code == 429:
            print(f"Rate limit ativado na requisição {i+1}!")
            break
    except Exception as e:
        print(f"Erro: {e}")
    time.sleep(0.1)