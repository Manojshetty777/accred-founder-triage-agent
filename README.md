# Founder Submission Triage Agent

## Overview

A FastAPI-based startup pitch deck analysis tool that accepts a PDF pitch deck and returns structured investment insights.

## Features

* PDF Upload
* Pitch Deck Text Extraction
* Structured JSON Output
* Investment Summary Generation

## Tech Stack

* Python
* FastAPI
* PyPDF

## API Endpoint

POST /analyze-deck

### Input

Startup pitch deck PDF

### Output

```json
{
  "company": "QuickKart",
  "sector": "Quick Commerce",
  "stage": "Seed",
  "ask_amount": "₹5 Crore",
  "traction_stats": [],
  "red_flags": []
}
```

## Setup

Install dependencies:

pip install -r requirements.txt

Run:

uvicorn app:app --reload

Open:

http://127.0.0.1:8000/docs

## Future Improvements

* Gemini/OpenAI integration
* PPTX support
* OCR for image-heavy decks
* Startup scoring engine
* Investor matching recommendations

## Notes

This demo focuses on the end-to-end workflow and API architecture. The current implementation uses a mocked LLM response for demonstration purposes.
