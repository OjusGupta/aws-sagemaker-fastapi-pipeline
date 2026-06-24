from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sagemaker_client import get_sagemaker_prediction

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Live AI/ML Analytics Platform Framework Running Perfectly!"}

@app.post("/predict")
def predict(input_value: float):
    result = get_sagemaker_prediction(input_value)
    return {
        "input": input_value,
        **result
    }
