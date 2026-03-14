# Redis Cache Service with Python (Clean Architecture)

## Project Overview

This project is a **professional Python application** demonstrating the use of **Redis as a high-performance caching layer** using a **Clean Architecture structure**.

The system simulates a **Student Data Service** where student information is retrieved from a simulated database and cached using Redis to improve performance.

The main goal of this project is to demonstrate:

* Redis installation and usage
* Python integration with Redis
* Cache Hit / Cache Miss mechanism
* Clean Architecture project structure
* Separation of concerns between layers
* Production-style Python project organization

This repository is part of the **Special Topics course assignment** focusing on Redis implementation.

---

# System Architecture

The system follows **Clean Architecture principles**.

```
User
 ↓
Interface Layer (CLI)
 ↓
Use Case Layer
 ↓
Domain Layer
 ↓
Infrastructure Layer
 ↓
Redis Cache / Database
```

The application will:

1. Receive a **Student ID (NIM)** from the user
2. Check whether the data exists in **Redis Cache**
3. If found → **Cache HIT**
4. If not found → retrieve data from **Database**
5. Store the result in Redis
6. Return the student data to the user

---

# Project Structure

Copilot must generate the project with the following structure:

```
redis_project
│
├── app
│   │
│   ├── domain
│   │   └── student.py
│   │
│   ├── use_cases
│   │   └── get_student.py
│   │
│   ├── infrastructure
│   │   ├── redis_cache.py
│   │   └── database.py
│   │
│   ├── interfaces
│   │   └── cli.py
│   │
│   ├── web
│   │   └── api.py
│   │
│   └── __init__.py
│
├── main.py
├── requirements.txt
└── README.md
```

---

# Functional Requirements

The generated system must implement the following features:

### 1 Student Model

Create a **Student entity** containing:

* NIM
* Name
* Major

Example:

```
NIM: 101
Name: Andi
Major: Informatics
```

---

### 2 Simulated Database

Create a simulated database using a **Python dictionary** containing several students.

Example data:

```
101 → Andi – Informatics
102 → Budi – Information Systems
103 → Citra – Information Technology
```

The database module must contain a function:

```
get_student(nim)
```

---

### 3 Redis Cache Layer

Create a Redis caching system using **redis-py**.

Redis must:

* connect to `localhost`
* use port `6379`
* store JSON data
* support TTL (time to live)

Functions required:

```
get_cache(key)
set_cache(key, value)
delete_cache(key)
```

TTL must be **60 seconds**.

---

### 4 Use Case Layer

Create a **GetStudentUseCase** that performs the logic:

```
1 Check Redis cache
2 If data exists → return cached data (Cache HIT)
3 If not → retrieve from database (Cache MISS)
4 Save result into Redis
5 Return the data
```

The system must print:

```
Cache HIT (Redis)
```

or

```
Cache MISS (Database)
```

---

### 5 CLI Interface

Create a command line interface where the user can input a **Student ID (NIM)**.

Example:

```
Enter Student NIM: 101
```

Output example:

```
Cache MISS (Database)

Student Data
------------
NIM   : 101
Name  : Andi
Major : Informatics
```

Running the same query again should produce:

```
Cache HIT (Redis)
```

---

### 6 Web API (Optional but required for professional structure)

Create a simple **Flask API**.

Endpoint:

```
GET /student/<nim>
```

Example:

```
http://localhost:5000/student/101
```

Response JSON:

```
{
  "nim": "101",
  "name": "Andi",
  "major": "Informatics"
}
```

The API must use the **same use case logic**.

---

# Installation Guide

## 1 Install Redis

### Windows

Download Redis or run using WSL.

Start Redis server:

```
redis-server
```

Test connection:

```
redis-cli ping
```

Expected output:

```
PONG
```

---

## 2 Create Virtual Environment

```
python -m venv venv
```

Activate environment:

```
venv\Scripts\activate
```

---

## 3 Install Dependencies

```
pip install -r requirements.txt
```

---

# requirements.txt

Copilot must include:

```
redis
flask
```

---

# Running the Application

Run CLI version:

```
python main.py
```

Run Web API:

```
python app/web/api.py
```

---

# Expected Output Example

```
Enter Student NIM: 101

Cache MISS (Database)

Student Data
------------
NIM   : 101
Name  : Andi
Major : Informatics
```

Second run:

```
Cache HIT (Redis)
```

---

# Technical Requirements for Copilot

Copilot must generate code that:

* follows **Clean Architecture**
* uses **Redis for caching**
* uses **JSON serialization**
* implements **TTL caching**
* is **fully runnable**
* contains **proper error handling**
* uses **modular Python code**
* includes **docstrings in functions**

All modules must be **properly connected and importable**.

The project must run successfully using:

```
python main.py
```

without errors.

---

# Learning Objectives

This project demonstrates:

* Redis caching mechanism
* Clean architecture in Python
* Performance optimization using cache
* Layered software design
* Python backend system structure

---

# Author

Special Topics Course
Redis Implementation Project
