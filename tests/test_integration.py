import pytest
import time
from fastapi.testclient import TestClient
import sys
sys.path.append('src')
from main import app

@pytest.fixture
def client():
    """FastAPI test client for integration tests."""
    return TestClient(app)

class TestIntegration:
    
    def test_service_startup(self, client):
        """Test that service starts up correctly."""
        response = client.get("/health")
        assert response.status_code == 200
        
        # Service should be in starting or healthy state
        data = response.json()
        assert data["status"] in ["starting", "healthy"]
    
    def test_api_documentation(self, client):
        """Test that API documentation is accessible."""
        response = client.get("/docs")
        assert response.status_code == 200
    
    def test_openapi_spec(self, client):
        """Test that OpenAPI specification is available."""
        response = client.get("/openapi.json")
        assert response.status_code == 200
        
        spec = response.json()
        assert "openapi" in spec
        assert "info" in spec
        assert spec["info"]["title"] == "Chat Microservice"
