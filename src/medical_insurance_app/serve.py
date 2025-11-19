#TODO: fastapi app to serve model
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from medical_insurance_app.predict import load_model, predict

app = FastAPI()
model = load_model("models/medical_insurance_model.pkl")

@app.get("/")
def read_root():
    return {"message": "Welcome to the Medical Insurance Prediction APP!"}

@app.post("/predict/")
def make_prediction(input_data: dict):
    try:
        prediction = predict(model, input_data)
        return {"prediction": prediction}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))