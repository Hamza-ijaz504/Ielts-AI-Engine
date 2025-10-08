# analysis_engine.py

import librosa
import numpy as np
import nltk
import azure.cognitiveservices.speech as speechsdk

def analyze_fluency(waveform, sample_rate, transcript):
    words = transcript.split()
    num_words = len(words)
    duration = librosa.get_duration(y=waveform, sr=sample_rate)
    speech_rate = (num_words / duration) * 60 if duration > 0 else 0
    non_silent_intervals = librosa.effects.split(waveform, top_db=20)
    pauses = []
    if len(non_silent_intervals) > 1:
        for i in range(len(non_silent_intervals) - 1):
            pause_duration = (non_silent_intervals[i+1][0] - non_silent_intervals[i][1]) / sample_rate
            if pause_duration > 1.0:
                pauses.append(pause_duration)
    return {
        "speech_rate_wpm": round(speech_rate, 2),
        "pause_count": len(pauses),
        "average_pause_duration": round(np.mean(pauses) if pauses else 0, 2)
    }

def analyze_vocabulary(transcript):
    words = nltk.word_tokenize(transcript.lower())
    num_words = len(words)
    unique_words = set(words)
    num_unique_words = len(unique_words)
    lexical_diversity = num_unique_words / num_words if num_words > 0 else 0
    return {
        "total_words": num_words,
        "unique_words": num_unique_words,
        "lexical_diversity": round(lexical_diversity, 2)
    }

def analyze_grammar(transcript, lang_tool):
    matches = lang_tool.check(transcript)
    return {
        "error_count": len(matches),
    }

def analyze_pronunciation(audio_bytes, transcript, speech_key, speech_region):
    if not speech_key or not speech_region:
        return {"error": "Azure credentials not configured."}
    
    speech_config = speechsdk.SpeechConfig(subscription=speech_key, region=speech_region)
    audio_format = speechsdk.audio.AudioStreamFormat(samples_per_second=16000, bits_per_sample=16, channels=1)
    
    stream = speechsdk.audio.PushAudioInputStream(stream_format=audio_format)
    stream.write(audio_bytes)
    stream.close()

    audio_config = speechsdk.audio.AudioConfig(stream=stream)
    pronunciation_config = speechsdk.PronunciationAssessmentConfig(
        reference_text=transcript,
        grading_system=speechsdk.PronunciationAssessmentGradingSystem.HundredMark,
        granularity=speechsdk.PronunciationAssessmentGranularity.Phoneme,
    )

    speech_recognizer = speechsdk.SpeechRecognizer(speech_config=speech_config, audio_config=audio_config)
    pronunciation_config.apply_to(speech_recognizer)
    result = speech_recognizer.recognize_once_async().get()

    if result.reason == speechsdk.ResultReason.RecognizedSpeech:
        pron_result = speechsdk.PronunciationAssessmentResult(result)
        return {
            "accuracy_score": pron_result.accuracy_score,
            "pronunciation_score": pron_result.pronunciation_score,
            "completeness_score": pron_result.completeness_score,
            "fluency_score": pron_result.fluency_score
        }
    else:
        return {"error": "Pronunciation assessment failed."}