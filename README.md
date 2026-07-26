# 🏥 Patient Management API using FastAPI

A RESTful Patient Management API built with **FastAPI** that allows users to manage patient records. This project demonstrates backend development fundamentals including request validation, computed fields, query parameters, path parameters, JSON file handling, exception handling, and interactive API documentation using Swagger UI.

---

## 🚀 Features

- View all patients
- View patient by ID
- Sort patients by Height, Weight, or BMI
- Create a new patient
- Automatic BMI calculation
- Automatic Health Verdict generation
- Request validation using Pydantic
- Path Parameters
- Query Parameters
- JSON-based data storage
- Proper HTTP Exception handling
- Interactive Swagger UI

---

## 🛠️ Tech Stack

- Python
- FastAPI
- Pydantic v2
- Uvicorn
- JSON

---

## 📂 Project Structure

```
patient-management-api-fastapi/
│
├── main.py
├── patients.json
├── requirements.txt
├── README.md

```

---

## 📦 Installation

### Clone the repository

```bash
git clone https://github.com/your-username/patient-management-api-fastapi.git
```

### Navigate to the project

```bash
cd patient-management-api-fastapi
```

### Create Virtual Environment

```bash
python -m venv myenv
```

### Activate Virtual Environment

Windows

```bash
myenv\Scripts\activate
```

Linux / macOS

```bash
source myenv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Server

```bash
uvicorn main:app --reload
```

---

## 📖 API Documentation

Once the server is running:

Swagger UI

```
http://127.0.0.1:8000/docs
```

ReDoc

```
http://127.0.0.1:8000/redoc
```

---

# API Endpoints

## GET /

Returns a welcome message.

---

## GET /about

Returns information about the API.

---

## GET /view

Returns all patient records.

---

## GET /patient/{patient_id}

Returns details of a patient using their ID.

Example

```
GET /patient/2
```

---

## GET /sort

Sort patients based on:

- height
- weight
- bmi

Query Parameters

```
sort_by
order
```

Example

```
/sort?sort_by=bmi&order=desc
```

---

## POST /create

Creates a new patient.

### Sample Request

```json
{
    "id": 10,
    "name": "Rahul",
    "city": "Delhi",
    "age": 24,
    "gender": "male",
    "height": 1.75,
    "weight": 70
}
```

### Sample Response

```json
{
    "message": "Patient created successfully"
}
```

---

# Validation

The API validates:

- Positive height
- Positive weight
- Valid gender values
- Required fields
- Duplicate Patient IDs

---

# BMI Calculation

BMI is calculated automatically using:

```
BMI = Weight / Height²
```

Health Verdict is automatically generated based on BMI.

---

# Error Handling

The API returns meaningful HTTP status codes.

Examples

- 400 Bad Request
- 404 Not Found
- 201 Created



# Author

**Ankit Yadav**

Backend Developer | Python | FastAPI | Learning Generative AI
