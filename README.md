# TestPilot AI – An Intelligent Software Testing and Test Reliability Analysis Platform

## 1. Project Overview

TestPilot AI is a software testing and quality assurance platform designed to improve software testing through intelligent automation and AI-assisted analysis.

The project aims to help developers and testers analyse software requirements, generate test scenarios, execute tests, diagnose failures, detect flaky tests, and evaluate software quality.

This repository currently contains the prototype implementation of the **Requirement Intelligence Module**.

## 2. Project Objectives

- Analyse software requirements provided as text.
- Allow users to upload requirement documents in TXT format.
- Identify important actions and expected behaviour from requirements.
- Generate structured test scenarios automatically.
- Provide a simple interface for requirement analysis.

## 3. Project Modules

1. Requirement Intelligence
2. AI-Powered Test Generation
3. Automated Test Execution
4. Intelligent Failure Diagnosis
5. Flaky Test Detection
6. Test Quality and Reliability Analytics

## 4. Technology Stack

- **Backend:** Python, FastAPI
- **Frontend:** HTML, CSS, JavaScript
- **Testing:** Pytest
- **API Testing:** Swagger UI
- **Version Control:** Git
- **Repository Hosting:** GitHub
- **Project Management:** Jira

## 5. Implemented Module

### Requirement Intelligence

The Requirement Intelligence Module accepts software requirements as text or TXT file uploads. It analyses the requirements, identifies relevant actions, and generates structured test scenarios.

Implemented features:
- Manual requirement text input.
- TXT requirement file upload.
- Requirement analysis using Python.
- Identification of requirement keywords and actions.
- Automatic generation of test scenarios.
- Frontend display of analysis results.

## 6. Project Structure

```text
TestPilot-AI/
│
├── backend/
│   ├── main.py
│   ├── analyzer.py
│   └── test_generator.py
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── tests/
│   ├── test_analyzer.py
│   └── test_generator.py
│
├── requirements.txt
├── login_requirements.txt
├── README.md
└── .gitignore
```

## 7. Installation and Execution

### Step 1: Clone the repository

```bash
git clone https://github.com/alishasajeev/TestPilot-AI-Devops.git
cd TestPilot-AI-Devops
```

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

### Step 3: Activate the virtual environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Start the backend

```bash
uvicorn backend.main:app --reload
```

Backend API: http://127.0.0.1:8000

API documentation: http://127.0.0.1:8000/docs

### Step 6: Start the frontend

Open another terminal:

```bash
cd frontend
python -m http.server 5500
```

Open the frontend at:

http://localhost:5500

## 8. Running Tests

Run the automated tests from the project root:

```bash
pytest
```

The current test suite contains 9 tests covering the requirement analyser and test scenario generator.

## 9. Team Members

- Alisha Sajeev
- Anzil Sultan
- Austin C Sajan

## 10. Version Control and Project Management

Git and GitHub are used for source code management and collaboration. Jira is used to manage project requirements, user stories, tasks, sprint planning, and progress tracking.

Git branches and commits are used to track development changes, while GitHub pull requests support code review and merging.

## 11. Repository

GitHub: https://github.com/alishasajeev/TestPilot-AI-Devops
