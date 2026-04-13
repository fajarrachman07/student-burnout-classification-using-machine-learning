import os
import joblib
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "best_model.pkl")

def load_model():
    return joblib.load(MODEL_PATH)

def make_prediction(input_data: pd.DataFrame):
    model = load_model()
    prediction = model.predict(input_data)
    return prediction[0]