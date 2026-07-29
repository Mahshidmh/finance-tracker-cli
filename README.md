# Personal Finance Tracker CLI

A command-line personal finance tracker built with Python and PostgreSQL.

This project demonstrates a structured backend application using separation of concerns, repository pattern, database integration and automated testing.

On first launch, the application automatically creates the required transactions table if it does not already exist.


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
 └── Service Layer
      └── Repository Layer
           └── PostgreSQL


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

- Python 3.10+
- PostgreSQL
- psycopg2
- pytest
- python-dotenv
- Linux / WSL


## Project Structure

finance_tracker/
├── cli/            # Command-line interface
├── database/       # Database initialization and connections
├── models/         # Domain models
├── repositories/   # Data access layer
├── services/       # Business logic
├── tests/          # Automated tests
├── utils/          # Input helpers and custom exceptions
└── main.py         # Application entry point

## Prerequisites

Before running the project, make sure you have:

- Python 3.10 or later
- PostgreSQL installed and running
- Git

## Installation

1. Clone the repository:

```bash
git clone https://github.com/Mahshidmh/finance_tracker.git
cd finance_tracker
```

2. Create a virtual environment:

```bash
python3 -m venv .venv
```

3. Activate the virtual environment:

Linux/macOS:
```bash
source .venv/bin/activate
```

Windows Powershell:

```bash
.venv\Scripts\Activate.ps1
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```


## Database Setup

Create a PostgreSQL database:

```sql
CREATE DATABASE finance_tracker;
```

Create a `.env` file in the project root:

```env
DB_NAME=finance_tracker
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

On the first application launch, the required `transactions` table will be created automatically if it does not already exist.


## Running Tests

Run:

```bash
pytest
```

Expected result:

passed

## Running Application

On first launch, the application automatically creates the required database table if it does not already exist.

Start the CLI application:

```bash
python main.py
```

## Future Improvements

- SQLAlchemy integration
- Better command-line argument handling
- Data export/import functionality
- Logging system
- FastAPI web API version
