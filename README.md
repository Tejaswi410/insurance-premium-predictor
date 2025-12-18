# Insurance Premium Predictor

This repository contains a machine learning application built with **FastAPI** that predicts insurance premium categories based on user demographics and health information.

## Features

* **Machine Learning Inference**: Uses a pre-trained Scikit-Learn model to categorize insurance premiums.
* **FastAPI Framework**: Provides high-performance RESTful API endpoints.
* **Data Validation**: Implements Pydantic models for strict input validation and automated BMI calculation.
* **Dockerized**: Fully containerized for consistent deployment across environments.

---

## Project Structure

```text
├── app.py                  # Main FastAPI application and routes
├── model/
│   ├── model.pkl           # Pre-trained ML model (binary)
│   └── predict.py          # Inference logic and data preprocessing
├── schema/
│   ├── user_input.py       # Pydantic model for input validation
│   └── prediction_response.py # Pydantic model for API responses
├── Dockerfile              # Docker container configuration
└── requirements.txt        # Python dependencies

```

---

## API Endpoints

### 1. Home

* **URL**: `/`
* **Method**: `GET`
* **Description**: Returns a simple welcome message.

### 2. Health Check

* **URL**: `/health`
* **Method**: `GET`
* **Description**: Returns the model version and status (whether the model is successfully loaded).

### 3. Predict Premium

* **URL**: `/predict`
* **Method**: `POST`
* **Payload**: Requires user details including age, weight, height, gender, smoking status, number of children, and region.
* **Response**: Returns the predicted premium category, a confidence score, and the probability distribution across all classes.

---

## Installation & Setup

### Prerequisites

* Python 3.11
* Docker (optional)

### Local Setup

1. **Install dependencies**:
```bash
pip install -r requirements.txt

```


2. **Run the application**:
```bash
uvicorn app:app --host 0.0.0.0 --port 8000

```



### Docker Setup

1. **Build the image**:
```bash
docker build -t insurance-predictor .

```


2. **Run the container**:
```bash
docker run -p 8000:8000 insurance-predictor

```


The application will be available at `http://localhost:8000`.

---

## Technical Details

* **Base Image**: `python:3.11-slim`.
* **Key Libraries**: `fastapi`, `pydantic`, `scikit-learn`, `pandas`, `uvicorn`.
* **Model Version**: `1.0.0`.
* **Input Features**: The application automatically calculates **BMI** and encodes categorical variables (gender, smoker, region) into numerical formats before passing them to the model.
