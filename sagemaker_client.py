import boto3
import json

sagemaker_runtime = boto3.client("sagemaker-runtime", region_name="ap-south-1")
ENDPOINT_NAME = "sagemaker-scikit-learn-2026-06-23-10-15-32-823"

def get_sagemaker_prediction(input_value: float):
    try:
        payload = json.dumps([[input_value]])
        response = sagemaker_runtime.invoke_endpoint(
            EndpointName=ENDPOINT_NAME,
            ContentType="application/json",
            Body=payload
        )
        result_string = response["Body"].read().decode("utf-8").strip()
        prediction = json.loads(result_string)
        return {"status": "success", "prediction": prediction[0][0]}
    except Exception as e:
        return {"status": "error", "message": str(e)}
