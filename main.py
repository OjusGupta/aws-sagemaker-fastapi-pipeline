import logging
import os
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sagemaker_client import get_sagemaker_prediction

# Load environment variables from .env file
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="AWS SageMaker FastAPI Pipeline",
    description="Production-ready REST API for SageMaker ML predictions",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup_event():
    """Log application startup"""
    logger.info("AWS SageMaker FastAPI Pipeline started")
    logger.info(f"SageMaker Endpoint: {os.getenv('SAGEMAKER_ENDPOINT_NAME', 'Not configured')}")

@app.on_event("shutdown")
async def shutdown_event():
    """Log application shutdown"""
    logger.info("AWS SageMaker FastAPI Pipeline shutdown")

@app.get("/")
async def home():
    """Health check endpoint"""
    logger.info("Health check request received")
    return {"message": "Live AI/ML Analytics Platform Framework Running Perfectly!"}

@app.post("/predict")
async def predict(input_value: float):
    """
    ML Prediction endpoint.
    
    Args:
        input_value: Float value to be predicted
        
    Returns:
        Dictionary with prediction result
    """
    logger.info(f"Prediction request received with input: {input_value}")
    result = get_sagemaker_prediction(input_value)
    return {
        "input": input_value,
        **result
    }