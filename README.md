# Multimodal Legal Document Intelligence System

An AI-powered application that extracts, understands and analyzes
legal documents in PDF and image formats.

## Features

- PDF text extraction
- OCR for scanned documents
- LLM-based legal summarization
- Legal information extraction
- Structured JSON validation
- Model comparison
- 4-bit quantization experiments
- LoRA fine-tuning experiments

## Technology Stack

- Python
- PyTorch
- Hugging Face Transformers
- PaddleOCR
- PyMuPDF
- Pydantic
- FastAPI
- Streamlit

## Architecture

Document Upload
      |
Document Processing
      |
OCR / PDF Extraction
      |
Language Model
      |
Structured Analysis
      |
Dashboard

## Installation

Create a virtual environment:

python -m venv .venv

Activate it and install dependencies:

pip install -r requirements.txt

Install OCR dependencies separately.

## Run Backend

python run.py

## Run Frontend

streamlit run frontend/streamlit_app.py

## API Documentation

http://127.0.0.1:8000/docs

## Disclaimer

This application is an educational AI research project.
Its output is not legal advice.
Always verify results against the original legal document.
## Model Quantization Experiment

- Model: Qwen2.5-0.5B-Instruct
- Framework: PyTorch + TorchAO
- Quantization: INT8 Weight-Only
- Device: CPU

### Results

| Metric | FP32 | INT8 |
|---|---:|---:|
| Parameter storage | 2403.90 MB | 992.84 MB |
| Inference | Successful | Successful |

Storage reduction: 58.70%

### Observation
INT8 inference completed successfully. However, generated
legal content contained unsupported statements. Quantization
reduced parameter storage, but factual accuracy was not
established or guaranteed.

Further improvements in prompting, evidence validation
and model evaluation are required.