# Personal Finance Tracker CLI

A command-line personal finance tracker built with Python and PostgreSQL.

This project demonstrates a structured backend application using separation of concerns, repository pattern, database integration, automated testing, and Linux development workflow.

## Features

- Add income and expense transactions
- View all transactions
- Update transactions
- Delete transactions
- Generate financial summaries
- PostgreSQL database persistence
- Automated testing with pytest

## Architecture

The application follows a layered architecture:


CLI
|
Service Layer
|
Repository Layer
|
PostgreSQL Database


### Layers

**CLI**
- Handles user input and application interaction

**Service Layer**
- Contains business logic and application rules

**Repository Layer**
- Handles database operations and data access

**Models**
- Defines application entities and data structures

## Technologies

- Python 3.14
- PostgreSQL
- psycopg2
- pytest
- python-dotenv
- Linux / WSL

## Project Structure


finance_tracker/
│
├── main.py
├── cli/
├── database/
├── models/
├── repositories/
├── services/
├── tests/
├── utils/
├── requirements.txt
└── .env


## Installation

Clone the repository:

```bash
git clone <repository-url>
cd finance_tracker

Create a virtual environment:

python3 -m venv .venv

Activate the virtual environment:

Linux:

source .venv/bin/activate

Install dependencies:

pip install -r requirements.txt
Database Setup

Create PostgreSQL database:

CREATE DATABASE finance_tracker;

Create a .env file in the project root:

DB_NAME=finance_tracker
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
Running Tests

Run:

pytest

Expected result:

7 passed
Running Application

Start the CLI application:

python main.py
Future Improvements

Possible future improvements:

SQLAlchemy integration
Better command-line argument handling
Data export/import functionality
Logging system
FastAPI web API version
