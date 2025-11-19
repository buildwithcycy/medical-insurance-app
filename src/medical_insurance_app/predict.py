import pickle
from loguru import logger
import sklearn
import pandas as pd


def load_model(model_path: str):
    """Load the trained model from the specified path."""
    logger.info(f"Loading model from {model_path}")
    with open(model_path, "rb") as f:
        model = pickle.load(f)
        logger.info("Model loaded successfully")
    return model


def predict(model, input_data: dict):
    """Run inference using the loaded model and input data."""
    logger.info(f"Making prediction for input data: {input_data}")
    # Convert input data to DataFrame
    input_df = pd.DataFrame([input_data])
    # Perform prediction 
    prediction = model.predict(input_df)
    logger.info(f"Prediction result: {prediction}")
    return prediction[0]
     # Placeholder for actual prediction logic

if __name__ == "__main__":
    # Example usage
    model = load_model("models/medical_insurance_model.pkl")
    sample_input = {
        "age": 29,
        "bmi": 27.9,
        "children": 0,
        "smoker": "no",
        "region": "southwest",
        "sex": "female",
        "charges": 16884.92,
        "insuranceclaim": 1,
        "race": "white",
        "education": "bachelor",
        "income": 55000,
        "employment_status": "employed",
        "marital_status": "single",
        "kidney_disease": 0,
        "heart_disease": 0,
        "hypertension": 0,
        "diabetes": 0,
        "hba1c": 5.4,
        "ldl": 110,
        "hdl": 50,
        "triglycerides": 150,
        "systolic_bp": 120,
        "diastolic_bp": 80,
        "physical_activity": 'moderate',
        "alcohol_consumption": 'occasional',
        "mental_health": 'good',
        "chronic_count": 0,
        "cancer_history": 0,
        "cardiovascular_disease": 0,
        "asthma": 0,
        "copd": 0, "liver_disease": 0,
        "arthritis": 0,
        "dependents": 0,
        "urban_rural": 'urban',
        "smoker": 'no',
        "physical_activity": 'moderate',
        "dependents": '0',
        "cancer_history":'no',
        "alcohol_freq": 'occasional'
        }
    prediction = predict(model, sample_input)
    logger.info(f"Prediction: {prediction}")