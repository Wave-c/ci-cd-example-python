from fastapi.testclient import TestClient

import os
print(os.getcwd())

import sys
print(sys.path)

from app.main import app

client = TestClient(app)

def test_hello():
    response = client.get("/api/hello")
    
    assert response.status_code == 200
    assert response.json() == "Hello World!!!"