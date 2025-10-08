# main.py

import os
import io
import librosa
import numpy as np
import uvicorn
from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse

#  Import custom modules
from model_loader import transcriber, lang_tool
from analysis_engine import analyze_fluency, analyze_vocabulary, analyze_grammar, analyze_pronunciation
from scoring import calculate_band_score

# Azure Credentials
AZURE_SPEECH_KEY = os.environ.get('AZURE_SPEECH_KEY')
AZURE_SPEECH_REGION = os.environ.get('AZURE_SPEECH_REGION')

# Initialize FastAPI App
app = FastAPI(
    title="IELTS Speaking Assessment AI",
    description="An AI-powered engine to analyze and score IELTS speaking performance.",
    version="1.1.0", 
)

# API Endpoints 
@app.get("/")
def read_root():
    return {"status": "ok", "message": "IELTS Speaking AI Engine is running!"}

@app.post("/analyze")
async def analyze_speaking(audio_file: UploadFile = File(...)):
    """
    Orchestrates the full analysis pipeline for an uploaded audio file.
    """
    audio_bytes_raw = await audio_file.read()
    waveform, _ = librosa.load(io.BytesIO(audio_bytes_raw), sr=16000, mono=True)
    azure_audio_bytes = (waveform * 32767).astype(np.int16).tobytes()
    transcript = transcriber(waveform)["text"].strip()
    if not transcript: transcript = " "

    fluency_metrics = analyze_fluency(waveform, 16000, transcript)
    vocabulary_metrics = analyze_vocabulary(transcript)
    grammar_metrics = analyze_grammar(transcript, lang_tool)
    pronunciation_metrics = analyze_pronunciation(azure_audio_bytes, transcript, AZURE_SPEECH_KEY, AZURE_SPEECH_REGION)

    # THIS IS THE PROFESSIONAL ERROR HANDLING
    if "error" in pronunciation_metrics:
        # If pronunciation assessment failed, return a specific error response
        # instead of an incomplete band score.
        return JSONResponse(
            status_code=503, # Service Unavailable
            content={
                "error": "Pronunciation analysis failed.",
                "detail": pronunciation_metrics["error"],
                "message": "Could not calculate a complete band score. Please try again later."
            }
        )

    # Calculate Final Score 
    band_score_result = calculate_band_score(fluency_metrics, vocabulary_metrics, grammar_metrics, pronunciation_metrics)

    #  Return the final structured response
    return {
        "band_score_analysis": band_score_result,
        "filename": audio_file.filename,
        "transcript": transcript,
        "detailed_metrics": {
            "fluency": fluency_metrics,
            "vocabulary": vocabulary_metrics,
            "grammar": grammar_metrics,
            "pronunciation": pronunciation_metrics
        }
    }

# Run Block
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)