# Healthtech AI Explorer

Monorepo for a simple Healthtech AI Explorer:

- `backend/`: FastAPI API (calls a local LLM via Ollama).
- `frontend/`: React + TypeScript UI.

Example inputs:

Cardiology:
Predict risk of heart failure in patients using electronic health records.

Detect atrial fibrillation risk using wearable heart rate data.

Predict 30-day hospital readmission for heart failure patients using EHR data.

Radiology:
Detect pneumonia from chest X-ray images.

Automate detection of brain tumors using MRI scans.

Detect early-stage lung cancer from CT scan images.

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

{
  "domain": "oncology",
  "problem": "detect melanoma from dermatoscopy images",
  "model": "fast"
}

{
  "domain": "oncology",
  "problem": "early detection of lung cancer using CT scans",
  "model": "fast"
}
