from fastapi import FastAPI
from fastapi.responses import JSONResponse
from model.predict import predict_output
from schema.prediction_response import PredictionResponse
from schema.user_input import UserInput

app=FastAPI()

@app.get("/")
def home():
    return {"message":"Insurance Page Created"}


@app.get("/health")
def health_check():
    return {"status":"ok"}

@app.post("/predict",response_model=PredictionResponse)
def predict_premium(data: UserInput):
    try:
        prediction = predict_output(data)
        return JSONResponse(status_code=200,content={"predicted_category":prediction})

    except Exception as e:
        return JSONResponse(status_code=500,content={"message":str(e)})
