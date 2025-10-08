# model_loader.py

import torch
from transformers import pipeline
import language_tool_python

print("Loading the Whisper Speech-to-Text model...")
transcriber = pipeline(
    "automatic-speech-recognition",
    model="openai/whisper-base.en",
    chunk_length_s=30,
    device=0 if torch.cuda.is_available() else "cpu"
)
print("Whisper model loaded successfully.")

print("Loading LanguageTool for grammar check...")
lang_tool = language_tool_python.LanguageTool('en-US')
print("LanguageTool loaded.")