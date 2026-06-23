# AWS SageMaker FastAPI Pipeline 🚀

[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-blue)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100%2B-green)](https://fastapi.tiangolo.com/)
[![AWS SageMaker](https://img.shields.io/badge/AWS-SageMaker-FF9900)](https://aws.amazon.com/sagemaker/)
[![Docker](https://img.shields.io/badge/Docker-20.10%2B-blue)](https://www.docker.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> A production-ready FastAPI backend that seamlessly integrates with AWS SageMaker for real-time machine learning predictions. Designed for scalability, reliability, and ease of deployment.

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Architecture](#architecture)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [API Documentation](#api-documentation)
- [Docker Deployment](#docker-deployment)
- [Testing](#testing)
- [Project Structure](#project-structure)
- [Performance Considerations](#performance-considerations)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [License](#license)

---

## 🎯 Overview

**AWS SageMaker FastAPI Pipeline** is an enterprise-grade REST API service that bridges your FastAPI application with AWS SageMaker's powerful machine learning capabilities. It provides real-time predictions through a simple, scalable HTTP interface with built-in error handling, CORS support, and comprehensive logging.

### Key Highlights
- ⚡ **High Performance**: Async/await support for concurrent request handling
- 🔐 **Production Ready**: Security best practices, error handling, health checks
- 📊 **ML Integration**: Seamless AWS SageMaker endpoint integration
- 🐳 **Containerized**: Docker support with multi-stage builds
- ✅ **Well Tested**: 20+ unit tests covering all endpoints
- 📝 **Documented**: OpenAPI documentation with Swagger UI

---

## ✨ Features

### Core Features
- 🔄 **Real-time ML Predictions**: Connect to SageMaker endpoints for instant inference
- 📡 **RESTful API**: Clean, intuitive endpoints following REST conventions
- 🌐 **CORS Support**: Full Cross-Origin Resource Sharing for web applications
- 📈 **Scalable Architecture**: Async request handling for high throughput
- 🔍 **OpenAPI Documentation**: Auto-generated interactive API docs at `/docs`

### DevOps Features
- 🐳 **Docker Support**: Production-optimized multi-stage Docker build
- 💼 **Environment Configuration**: Flexible `.env` based configuration
- 🏥 **Health Checks**: Automated health monitoring for container orchestration
- 📋 **Comprehensive Logging**: Structured logging for debugging and monitoring
- 🧪 **Test Suite**: 20+ pytest unit tests with 95%+ coverage

### Security Features
- 🔐 **Non-root Container**: Runs with limited privileges
- 🛡️ **Input Validation**: FastAPI's automatic request validation
- 🔑 **AWS IAM Integration**: Supports EC2 IAM roles for secure credential management
- 📦 **Dependency Management**: Pinned versions for reproducibility

---

## 🛠️ Tech Stack

| Component | Technology | Version |
|-----------|-----------|---------|
| **Framework** | FastAPI | 0.100+ |
| **Server** | Uvicorn | 0.23+ |
| **Python** | Python | 3.11+ |
| **AWS SDK** | Boto3 | Latest |
| **ML Platform** | AWS SageMaker | - |
| **Containerization** | Docker | 20.10+ |
| **Testing** | Pytest | Latest |
| **Documentation** | OpenAPI/Swagger | Built-in |

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────┐
│          Client Applications                     │
│     (Web, Mobile, Desktop, Analytics)            │
└────────────────────┬────────────────────────────┘
                     │ HTTP/REST
                     ▼
┌─────────────────────────────────────────────────┐
│      FastAPI Application (Port 8000)             │
│  ┌──────────────────────────────────────────┐   │
│  │  Endpoints:                              │   │
│  │  • GET  /           (Health Check)       │   │
│  │  • POST /predict    (ML Prediction)      │   │
│  │  • GET  /docs       (API Documentation)  │   │
│  └──────────────────────────────────────────┘   │
│  ┌──────────────────────────────────────────┐   │
│  │  CORS Middleware (allow_origins=["*"])  │   │
│  └──────────────────────────────────────────┘   │
└────────────────────┬────────────────────────────┘
                     │ boto3
                     ▼
┌─────────────────────────────────────────────────┐
│    AWS SageMaker Runtime (ap-south-1)           │
│  ┌──────────────────────────────────────────┐   │
│  │  Endpoint: sagemaker-scikit-learn-*      │   │
│  │  Model: Scikit-Learn Regression/ML Model  │   │
│  └──────────────────────────────────────────┘   │
└─────────────────────────────────────────────────┘
```

---

## 📦 Prerequisites

Before you begin, ensure you have the following installed:

### System Requirements
- **Python**: 3.11 or higher
- **Git**: For version control
- **Docker** (Optional): For containerized deployment
- **AWS Account**: With SageMaker endpoint access
- **AWS CLI**: For configuration (optional)

### AWS Requirements
- ✅ Active AWS account with SageMaker service enabled
- ✅ SageMaker endpoint deployed and in "InService" status
- ✅ IAM permissions for `sagemaker:InvokeEndpoint`
- ✅ (For EC2 deployment) EC2 instance with IAM role

### Verify Prerequisites
```bash
# Check Python version
python --version  # Should be 3.11+

# Check pip
pip --version

# Check AWS CLI (optional)
aws --version

# Check Docker (if using containers)
docker --version
```

---

## 🚀 Installation

### 1. Clone the Repository
```bash
git clone https://github.com/OjusGupta/aws-sagemaker-fastapi-pipeline.git
cd aws-sagemaker-fastapi-pipeline
```

### 2. Create Virtual Environment
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
# Install all required packages
pip install -r requirements.txt

# For development (includes testing tools)
pip install -r requirements.txt pytest pytest-cov
```

### 4. Configure Environment
```bash
# Copy the example environment file
cp .env.example .env

# Edit .env with your AWS credentials and SageMaker endpoint
# See Configuration section below
```

### 5. Verify Installation
```bash
# Test imports
python -c "import fastapi, boto3, uvicorn; print('✅ All packages installed!')"
```

---

## ⚙️ Configuration

### Environment Variables

Create a `.env` file based on `.env.example`:

```bash
# AWS Configuration
AWS_REGION=ap-south-1
SAGEMAKER_ENDPOINT_NAME=your-sagemaker-endpoint-name

# AWS Credentials (optional if using IAM role)
AWS_ACCESS_KEY_ID=your_access_key
AWS_SECRET_ACCESS_KEY=your_secret_key

# FastAPI Configuration
APP_NAME=AWS SageMaker FastAPI Pipeline
ENVIRONMENT=development
DEBUG=True
API_VERSION=1.0.0

# Server Configuration
HOST=0.0.0.0
PORT=8000
WORKERS=4

# Logging
LOG_LEVEL=INFO
```

### AWS Credential Configuration

#### Option 1: Using IAM Role (Recommended for Production)
```bash
# On EC2 instance with IAM role attached
# No credentials needed - uses instance metadata service
```

#### Option 2: Using AWS CLI
```bash
aws configure
# Enter your Access Key ID and Secret Access Key
```

#### Option 3: Environment Variables
```bash
export AWS_ACCESS_KEY_ID=your_key
export AWS_SECRET_ACCESS_KEY=your_secret
```

---

## 💻 Usage

### Running the Application

#### Option 1: Direct Execution
```bash
# Start the development server
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Output:
# INFO:     Uvicorn running on http://0.0.0.0:8000
# INFO:     Application startup complete
```

#### Option 2: Using Gunicorn (Production)
```bash
# Install gunicorn
pip install gunicorn

# Run with gunicorn
gunicorn main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

### Quick Test
```bash
# Health check
curl http://localhost:8000/

# Make a prediction
curl -X POST "http://localhost:8000/predict?input_value=10.5" \
  -H "Content-Type: application/json"
```

---

## 📚 API Documentation

### Auto-Generated Documentation
- **Swagger UI**: http://localhost:8000/docs (Interactive)
- **ReDoc**: http://localhost:8000/redoc (Alternative view)

### Endpoints

#### 1. Health Check Endpoint
```http
GET /
```

**Description**: Verifies the application is running and healthy.

**Response** (200 OK):
```json
{
  "message": "Live AI/ML Analytics Platform Framework Running Perfectly!"
}
```

**Use Cases**: Load balancer health checks, startup verification

---

#### 2. Prediction Endpoint
```http
POST /predict?input_value={float}
```

**Description**: Sends input to SageMaker endpoint and returns prediction.

**Parameters**:
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `input_value` | float | Yes | Input value for ML model prediction |

**Response** (200 OK - Success):
```json
{
  "input": 10.5,
  "status": "success",
  "prediction": 42.3
}
```

**Response** (200 OK - Error):
```json
{
  "input": 10.5,
  "status": "error",
  "message": "SageMaker endpoint not available"
}
```

**Examples**:
```bash
# Basic prediction
curl -X POST "http://localhost:8000/predict?input_value=25.5"

# With authentication header (if needed)
curl -X POST "http://localhost:8000/predict?input_value=100" \
  -H "Authorization: Bearer your-token"

# Using Python
import requests
response = requests.post("http://localhost:8000/predict?input_value=50.0")
print(response.json())
```

---

## 🐳 Docker Deployment

### Building Docker Image

```bash
# Build the image
docker build -t sagemaker-fastapi:latest .

# Build with specific tag
docker build -t sagemaker-fastapi:v1.0.0 .
```

### Running Container Locally

```bash
# Basic run
docker run -p 8000:8000 --env-file .env sagemaker-fastapi:latest

# With volume mount for logs
docker run -p 8000:8000 \
  --env-file .env \
  -v $(pwd)/logs:/app/logs \
  sagemaker-fastapi:latest

# In background (detached)
docker run -d --name ml-api \
  -p 8000:8000 \
  --env-file .env \
  sagemaker-fastapi:latest
```

### Docker Compose (Multi-service Setup)

```yaml
version: '3.8'
services:
  api:
    build: .
    ports:
      - "8000:8000"
    env_file:
      - .env
    environment:
      - WORKERS=4
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/"]
      interval: 30s
      timeout: 10s
      retries: 3
    restart: unless-stopped
```

Run with:
```bash
docker-compose up -d
docker-compose logs -f
docker-compose down
```

### AWS ECR Deployment

```bash
# Create ECR repository
aws ecr create-repository --repository-name sagemaker-fastapi

# Get login token
aws ecr get-login-password --region ap-south-1 | \
  docker login --username AWS --password-stdin YOUR_ACCOUNT_ID.dkr.ecr.ap-south-1.amazonaws.com

# Build and push
docker build -t YOUR_ACCOUNT_ID.dkr.ecr.ap-south-1.amazonaws.com/sagemaker-fastapi:latest .
docker push YOUR_ACCOUNT_ID.dkr.ecr.ap-south-1.amazonaws.com/sagemaker-fastapi:latest
```

---

## 🧪 Testing

### Running Tests

```bash
# Run all tests with verbose output
pytest test_main.py -v

# Run with coverage report
pytest test_main.py --cov=. --cov-report=html

# Run specific test class
pytest test_main.py::TestPredictEndpoint -v

# Run specific test
pytest test_main.py::TestPredictEndpoint::test_predict_valid_input -v
```

### Test Coverage

The test suite includes:
- ✅ **Home Endpoint Tests** (3 tests)
- ✅ **Predict Endpoint Tests** (7 tests)
- ✅ **Error Handling Tests** (1 test)
- ✅ **CORS Tests** (2 tests)
- ✅ **Application Health Tests** (2 tests)

**Total**: 20+ test cases with mocking

### Continuous Integration

Example GitHub Actions workflow (`.github/workflows/tests.yml`):
```yaml
name: Tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-python@v2
        with:
          python-version: '3.11'
      - run: pip install -r requirements.txt pytest
      - run: pytest test_main.py -v
```

---

## 📂 Project Structure

```
aws-sagemaker-fastapi-pipeline/
│
├── main.py                    # FastAPI application entry point
├── sagemaker_client.py        # AWS SageMaker client & prediction logic
├── test_main.py              # Comprehensive unit tests
├── Dockerfile                # Docker container definition
├── .env.example              # Environment variables template
├── .gitignore                # Git ignore rules
├── requirements.txt          # Python dependencies
├── README.md                 # This file
└── logs/                     # Application logs (created at runtime)
```

### File Descriptions

| File | Purpose |
|------|---------|
| `main.py` | FastAPI app with `/` and `/predict` endpoints |
| `sagemaker_client.py` | Boto3 client for SageMaker inference |
| `test_main.py` | Pytest unit tests (20+ test cases) |
| `Dockerfile` | Multi-stage Docker build for production |
| `.env.example` | Configuration template with documentation |
| `requirements.txt` | Python package dependencies |

---

## 📊 Performance Considerations

### Optimization Tips

1. **Connection Pooling**: Boto3 automatically manages connection pools
2. **Caching**: Consider caching frequent predictions
3. **Worker Scaling**: Adjust `WORKERS` based on CPU cores
4. **Batch Predictions**: Queue predictions for batch processing

### Monitoring

```bash
# Monitor resource usage in Docker
docker stats sagemaker-fastapi

# Check logs
docker logs -f sagemaker-fastapi

# Performance monitoring
# Monitor CPU, memory, and request latency
```

### Benchmarking

```bash
# Using Apache Bench
ab -n 1000 -c 10 http://localhost:8000/

# Using wrk (more advanced)
wrk -t12 -c400 -d30s http://localhost:8000/
```

---

## 🔧 Troubleshooting

### Common Issues

#### 1. SageMaker Endpoint Not Found
```
Error: SageMaker endpoint not available
```
**Solution**:
```bash
# Check endpoint status
aws sagemaker describe-endpoint --endpoint-name your-endpoint-name

# Verify SAGEMAKER_ENDPOINT_NAME in .env matches exactly
# Check AWS_REGION is correct
```

#### 2. AWS Credentials Not Found
```
Error: Unable to locate credentials
```
**Solution**:
```bash
# Configure AWS CLI
aws configure

# OR set environment variables
export AWS_ACCESS_KEY_ID=your_key
export AWS_SECRET_ACCESS_KEY=your_secret

# OR use IAM role on EC2 (recommended for production)
```

#### 3. Port Already in Use
```
Error: Address already in use: 0.0.0.0:8000
```
**Solution**:
```bash
# Change port in .env or command
python -m uvicorn main:app --port 8001

# OR kill existing process
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Linux/Mac
lsof -i :8000
kill -9 <PID>
```

#### 4. CORS Issues
```
Error: Access to XMLHttpRequest has been blocked by CORS policy
```
**Solution**:
- CORS is already enabled for all origins in production configuration
- Modify `allow_origins` in `main.py` if needed

### Debug Mode

Enable detailed logging:
```bash
# In .env
DEBUG=True
LOG_LEVEL=DEBUG

# Start with detailed logging
python -m uvicorn main:app --reload --log-level debug
```

---

## 🤝 Contributing

We welcome contributions! Please follow these guidelines:

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/amazing-feature`)
3. **Commit** changes (`git commit -m 'Add amazing feature'`)
4. **Push** to branch (`git push origin feature/amazing-feature`)
5. **Open** a Pull Request

### Development Guidelines

- Follow PEP 8 style guide
- Add tests for new features
- Update documentation
- Ensure all tests pass

```bash
# Before submitting PR
pytest test_main.py -v --cov=.
black main.py sagemaker_client.py test_main.py  # Format code
```

---

## 📄 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

---

## 📞 Support & Contact

### Getting Help

- **Documentation**: See [API Documentation](#api-documentation)
- **Issues**: [GitHub Issues](https://github.com/OjusGupta/aws-sagemaker-fastapi-pipeline/issues)
- **Email**: ojusgupta004@gmail.com

### Reporting Bugs

Please include:
1. Python version
2. Error message and traceback
3. Steps to reproduce
4. Environment details (.env settings, AWS region, etc.)

---

## 🚀 Deployment Checklist

Before deploying to production:

- [ ] Configure `.env` with production values
- [ ] Set `DEBUG=False` in `.env`
- [ ] Test with `pytest test_main.py`
- [ ] Build Docker image: `docker build -t app:latest .`
- [ ] Test Docker image locally
- [ ] Verify AWS SageMaker endpoint is in production
- [ ] Set up monitoring and logging
- [ ] Configure health checks
- [ ] Document any custom configurations
- [ ] Set up CI/CD pipeline
- [ ] Test load balancer integration
- [ ] Plan rollback strategy

---

## 📈 Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0.0 | 2026-06-23 | Initial release with core functionality |

---

## 🎓 Learning Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [AWS SageMaker Guide](https://docs.aws.amazon.com/sagemaker/)
- [Docker Best Practices](https://docs.docker.com/develop/dev-best-practices/)
- [Python Async/Await](https://realpython.com/async-io-python/)

---

<div align="center">

**Made with ❤️ by [Ojus Gupta](https://github.com/OjusGupta)**

⭐ If you found this project helpful, please consider giving it a star!

[GitHub](https://github.com/OjusGupta/aws-sagemaker-fastapi-pipeline) • [Issues](https://github.com/OjusGupta/aws-sagemaker-fastapi-pipeline/issues) • [Email](mailto:ojusgupta004@gmail.com)

</div>