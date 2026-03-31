# Healthtech AI Explorer

Monorepo for a simple Healthtech AI Explorer:

- `backend/`: FastAPI API (calls a local LLM via Ollama).
- `frontend/`: React + TypeScript UI.


HealthTech AI Explorer is an AI-powered platform designed to help users explore healthcare problems and connect them with relevant AI approaches, datasets, research, and system architectures.

The goal is to provide a structured starting point for building AI solutions, reducing the need to manually search across multiple sources.

---

## Overview

The system allows users to input a healthcare problem and generates:

- AI approaches that can solve the problem
- Relevant datasets
- Technical challenges
- Feasibility insights
- System architecture
- Research papers (via ArXiv)

It is designed as an exploration tool, not a replacement for deep research.

---

## Tech Stack

### Frontend
- React
- TypeScript
- Vite
- React Flow

### Backend
- Python
- FastAPI
- Uvicorn

### AI Integration
- Llama
- Mistral
- Phi-3

### Infrastructure
- Docker
- REST APIs

---

## Running Locally (Without Docker)

### Backend Setup

```
cd backend
python -m venv venv
venv\Scripts\activate   # Windows
# source venv/bin/activate   # Mac/Linux

pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

```
Swagger UI:

http://localhost:8000/docs

Frontend Setup

```
cd frontend
npm install
npm run dev

Frontend URL:

http://localhost:5173

```

Running with Docker
docker-compose up --build

Access services:

Frontend:

http://localhost:5173

Backend:

http://localhost:8000

Swagger:

http://localhost:8000/docs
Environment Variables

Create .env files locally (not committed to Git):

Backend .env
API_KEYS=your_api_keys_here

Frontend .env
VITE_API_BASE_URL=http://localhost:8000/api

## Example Workflow

Select a healthcare domain
Enter a problem (e.g., early detection of lung cancer)

Generate AI insights:
AI approaches
datasets
challenges
feasibility
architecture
research papers
Current Status

AI problem exploration system implemented
Multi-LLM integration (Llama, Mistral, Phi-3)
ArXiv research integration
Interactive architecture visualization
Dockerized setup
Upcoming Work
Clinical Coding Explorer (document to medical codes)
Advanced document processing
Improved AI explainability
UI/UX enhancements

## Motivation
Building AI systems involves more than models. It requires structuring data, designing pipelines, and connecting insights into usable workflows.

This project focuses on exploring that process in the healthcare domain.

Contributing:
Contributions, ideas, and feedback are welcome.

Open to collaboration and opportunities related to AI systems, data engineering, and full stack development.


---

Example inputs:

Cardiology:
Predict risk of heart failure in patients using electronic health records.


Oncology:
Predict treatment response in breast cancer patients using genomic data.

Detect skin cancer from dermatoscopy images.

Predict cancer recurrence risk using genomic and clinical data.

Example backend input:

{
  "domain": "radiology",
  "problem": "automatic brain tumor segmentation using MRI images",
  "model": "fast"
}


