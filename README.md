#UPI-Guard: Fraud Detection API

A lightweight, secure REST API built with FastAPI and SQLite designed to analyze UPI transactions, flag risk levels, and block suspicious activity.

##Key Features
* **API Key Security**: Endpoint protection using 'X-API-Key' header authentication.
* **Risk Engine**: Automated rule evaluation for low, medium, and high-risk accounts.
* **Database Persistence**: Stores all transaction logs in SQLite via SQLAlchemy.
* **Automated Testing**: Full test coverage using 'pytest' and FastAPI 'TestClient'.

## Tech Stack
* **Framework**: FastAPI
* **Database**: SQLite / SQLAlchemy
* **Testing**: Pytest
* **Language**: Python 3.13

## Running the API
' ' 'bash
uvicorn main:app --reload
