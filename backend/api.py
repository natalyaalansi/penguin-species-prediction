import pickle
import pandas as pd
import uvicorn
import sqlite3
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

with open('ml/model.pkl', 'rb') as f:
    saved_model = pickle.load(f)
model = saved_model['model']
model_columns = saved_model['columns']

class PredictionInput(BaseModel):
    bill_length_mm: float
    bill_depth_mm: float
    flipper_length_mm: float
    body_mass_g: float
    island_Biscoe: bool
    island_Dream: bool
    island_Torgersen: bool

@app.post("/predict_model")
def predict_model(input_data: PredictionInput):
    new_data = pd.DataFrame([input_data.model_dump()])
    new_data = new_data[model_columns]
    prediction = model.predict(new_data)
    result = prediction[0]

    if input_data.island_Biscoe:
        island = "Biscoe"
    elif input_data.island_Dream:
        island = "Dream"
    else:
        island = "Torgersen"
    conn = sqlite3.connect("db/history.db")
    conn.execute("INSERT INTO history (bill_length_mm, bill_depth_mm, flipper_length_mm, body_mass_g, island, prediction) VALUES (?, ?, ?, ?, ?, ?)",
    (input_data.bill_length_mm, input_data.bill_depth_mm, input_data.flipper_length_mm, input_data.body_mass_g, island, result)
    )
    conn.commit()
    conn.close()
    
    return {"prediction": result}

@app.get("/history")
def history():
    conn = sqlite3.connect("db/history.db")
    df = pd.read_sql_query("SELECT id, bill_length_mm AS bill_length, bill_depth_mm AS bill_depth, " \
    "flipper_length_mm AS flipper, body_mass_g AS mass, island, prediction AS result FROM history ORDER BY id ASC", conn)
    conn.close()
    return df.to_dict(orient="records")

if __name__ == '__main__':
    uvicorn.run(
        app,
        host="127.0.0.1",
        port=5000
    )