# Penguin Species Prediction

Machine learning web application for penguin species prediction using FastAPI and Streamlit.

## Features

* Penguin species prediction
* FastAPI backend
* Streamlit frontend
* SQLite prediction history
* Random Forest classification model

## Project Structure

```text
backend/
├── api.py
├── db/
│   ├── history.db
│   └── init_db.py
└── ml/
    ├── model.pkl
    └── train.ipynb

frontend/
└── app_streamlit.py

data/
└── penguins.csv
```

## Create Virtual Environment (Optional)

```bash
python3 -m venv venv
source venv/bin/activate
```

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Project

### 1. Initialize database

```bash
cd backend/db
python3.11 init_db.py
```

### 2. Run FastAPI backend

```bash
cd backend
python3.11 api.py
```

Backend server:

```text
http://127.0.0.1:5000
```

### 3. Run Streamlit frontend

From project root:

```bash
streamlit run frontend/app_streamlit.py
```

Frontend UI:

```text
http://localhost:8501
```