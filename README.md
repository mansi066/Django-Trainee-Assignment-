# Django Trainee Assignment

This repository contains solutions for Python and Django assignments related to Django Signals and Custom Python Classes.

## Topics Covered

### 1. Django Signals

This section demonstrates the behavior of Django Signals through practical examples.

#### Question 1: Are Django Signals Synchronous or Asynchronous?
- Demonstrates that Django signals execute synchronously by default.
- Includes a code example and output for verification.

#### Question 2: Do Django Signals Run in the Same Thread as the Caller?
- Compares thread IDs of the caller and signal handler.
- Shows that signals run in the same thread by default.

#### Question 3: Do Django Signals Run in the Same Database Transaction?
- Demonstrates transaction behavior using `transaction.atomic()`.
- Shows how signal execution is affected by transaction rollbacks.

**Project Location:** `signal_project/`

---

### 2. Rectangle Class (Custom Python Class)

Implementation of a custom `Rectangle` class with iterator functionality.

#### Features
- Stores `length` and `width`.
- Supports iteration using Python's iterator protocol.
- First yields:

```python
{'length': value}
```

- Then yields:

```python
{'width': value}
```

**Project Location:** `rectangle_class/`

---

## Setup and Execution

### Clone the Repository

```bash
git clone <repository-url>
cd Django-Trainee-Assignment
```

---

## Running the Django Signals Project

```bash
cd signal_project

python -m venv venv

# Activate virtual environment (Windows)
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Apply migrations
python manage.py migrate

# Run individual assignments
python manage.py synchronous
python manage.py thread
python manage.py transaction

# Run all tests/examples
python manage.py test_all
```

---

## Running the Rectangle Class Program

```bash
cd rectangle_class

python rectangle.py
```

---
