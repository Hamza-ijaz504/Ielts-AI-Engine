# IELTS Speaking Assessment AI Engine

This project is a sophisticated AI-powered backend engine designed to analyze and provide a comprehensive, IELTS-style assessment of spoken English. It is built using Python and FastAPI, and serves as the core intelligence for a web or mobile application.

## Core Features

*   **Speech-to-Text:** High-accuracy transcription of audio recordings using OpenAI's Whisper model.
*   **Fluency Analysis:** Calculates key metrics like speech rate (words per minute) and pause count.
*   **Vocabulary Analysis:** Measures lexical diversity to assess the range of vocabulary used.
*   **Grammar Checking:** Identifies grammatical errors in the transcribed text.
*   **Pronunciation Assessment:** Provides a detailed, AI-generated score for pronunciation accuracy using Microsoft Azure's Cognitive Speech Service.
*   **Heuristic Band Scoring:** A custom algorithm that evaluates all metrics to produce an estimated IELTS band score from 1-9.

## Tech Stack

*   **Framework:** FastAPI
*   **Speech-to-Text:** OpenAI Whisper
*   **NLP Libraries:** NLTK, Librosa
*   **Grammar Engine:** LanguageTool
*   **Pronunciation API:** Microsoft Azure Speech Service

## API Endpoints

### Analyze Audio

*   **URL:** `/analyze`
*   **Method:** `POST`
*   **Body:** `multipart/form-data` with a single field `audio_file` containing the audio to be analyzed.
*   **Success Response:** A JSON object containing the full analysis, including the estimated band score, transcript, and detailed metrics for each assessment category.

## Setup & Installation

1.  Clone the repository.
2.  Create a virtual environment: `python -m venv venv`
3.  Activate the environment: `.\venv\Scripts\activate`
4.  Install dependencies: `pip install -r requirements.txt`
5.  Set environment variables for Azure credentials:
    ```bash
    setx AZURE_SPEECH_KEY "YOUR_AZURE_KEY"
    setx AZURE_SPEECH_REGION "YOUR_AZURE_REGION"
    ```
6.  Run the application: `uvicorn main:app --reload`