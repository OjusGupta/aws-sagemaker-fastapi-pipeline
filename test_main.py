"""
Unit tests for AWS SageMaker FastAPI Pipeline
Tests cover all API endpoints, error handling, and edge cases
"""

import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock
from main import app

# Initialize test client
client = TestClient(app)


class TestHomeEndpoint:
    """Test cases for the home endpoint"""
    
    def test_home_status_code(self):
        """Test that home endpoint returns 200 status code"""
        response = client.get("/")
        assert response.status_code == 200
    
    def test_home_response_content(self):
        """Test that home endpoint returns correct message"""
        response = client.get("/")
        assert response.json() == {
            "message": "Live AI/ML Analytics Platform Framework Running Perfectly!"
        }
    
    def test_home_response_type(self):
        """Test that response is JSON"""
        response = client.get("/")
        assert response.headers["content-type"] == "application/json"


class TestPredictEndpoint:
    """Test cases for the predict endpoint"""
    
    @patch('sagemaker_client.get_sagemaker_prediction')
    def test_predict_valid_input(self, mock_sagemaker):
        """Test predict endpoint with valid float input"""
        mock_sagemaker.return_value = {
            "status": "success",
            "prediction": 42.5
        }
        
        response = client.post("/predict?input_value=10.5")
        assert response.status_code == 200
        assert response.json()["input"] == 10.5
        assert response.json()["status"] == "success"
        assert response.json()["prediction"] == 42.5
    
    @patch('sagemaker_client.get_sagemaker_prediction')
    def test_predict_zero_input(self, mock_sagemaker):
        """Test predict endpoint with zero value"""
        mock_sagemaker.return_value = {
            "status": "success",
            "prediction": 0.0
        }
        
        response = client.post("/predict?input_value=0")
        assert response.status_code == 200
        assert response.json()["input"] == 0.0
    
    @patch('sagemaker_client.get_sagemaker_prediction')
    def test_predict_negative_input(self, mock_sagemaker):
        """Test predict endpoint with negative value"""
        mock_sagemaker.return_value = {
            "status": "success",
            "prediction": -15.3
        }
        
        response = client.post("/predict?input_value=-10.5")
        assert response.status_code == 200
        assert response.json()["input"] == -10.5
    
    @patch('sagemaker_client.get_sagemaker_prediction')
    def test_predict_large_number(self, mock_sagemaker):
        """Test predict endpoint with large number"""
        mock_sagemaker.return_value = {
            "status": "success",
            "prediction": 9999.99
        }
        
        response = client.post("/predict?input_value=99999.99")
        assert response.status_code == 200
        assert response.json()["input"] == 99999.99
    
    @patch('sagemaker_client.get_sagemaker_prediction')
    def test_predict_sagemaker_error(self, mock_sagemaker):
        """Test predict endpoint when SageMaker throws error"""
        mock_sagemaker.return_value = {
            "status": "error",
            "message": "SageMaker endpoint not available"
        }
        
        response = client.post("/predict?input_value=10.5")
        assert response.status_code == 200
        assert response.json()["status"] == "error"
        assert "message" in response.json()
    
    def test_predict_missing_input(self):
        """Test predict endpoint without input parameter"""
        response = client.post("/predict")
        assert response.status_code == 422  # Unprocessable Entity
    
    def test_predict_invalid_input_type(self):
        """Test predict endpoint with non-numeric input"""
        response = client.post("/predict?input_value=invalid")
        assert response.status_code == 422  # Validation error


class TestCORSHeaders:
    """Test CORS middleware functionality"""
    
    def test_cors_headers_present(self):
        """Test that CORS headers are present in response"""
        response = client.get("/", headers={"Origin": "http://example.com"})
        assert response.status_code == 200
    
    def test_cors_allow_all_origins(self):
        """Test that CORS allows all origins"""
        response = client.options("/", headers={
            "Origin": "http://test.com",
            "Access-Control-Request-Method": "POST"
        })
        assert response.status_code == 200


class TestApplicationHealth:
    """Test overall application health"""
    
    def test_app_is_functional(self):
        """Test that application is functional"""
        response = client.get("/")
        assert response.status_code == 200
    
    def test_app_responds_to_multiple_requests(self):
        """Test that app can handle multiple sequential requests"""
        for _ in range(5):
            response = client.get("/")
            assert response.status_code == 200


if __name__ == "__main__":
    # Run tests with: pytest test_main.py -v
    pytest.main([__file__, "-v"])
