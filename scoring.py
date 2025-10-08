def calculate_band_score(fluency, vocabulary, grammar, pronunciation):
    """Calculates an estimated IELTS band score based on a heuristic model."""
    
    
    # Fluency Score
    fluency_score = 0
    if fluency["speech_rate_wpm"] > 160: fluency_score += 50
    elif fluency["speech_rate_wpm"] > 140: fluency_score += 40
    elif fluency["speech_rate_wpm"] > 120: fluency_score += 30
    else: fluency_score += 15
    if fluency["pause_count"] < 5: fluency_score += 50
    elif fluency["pause_count"] < 10: fluency_score += 30
    else: fluency_score += 10
    
    # Vocabulary Score
    vocab_score = min(100, vocabulary["lexical_diversity"] * 250)
    
    # Grammar Score
    grammar_score = max(0, 100 - (grammar["error_count"] * 5))
    
    # Pronunciation Score
    pron_score = pronunciation.get("pronunciation_score", 0)
    
    # Final Calculation
    average_score = (fluency_score + vocab_score + grammar_score + pron_score) / 4
    
    # Map average score to IELTS band
    if average_score >= 90: band = 9.0
    elif average_score >= 85: band = 8.5
    elif average_score >= 80: band = 8.0
    elif average_score >= 75: band = 7.5
    elif average_score >= 70: band = 7.0
    elif average_score >= 65: band = 6.5
    elif average_score >= 60: band = 6.0
    elif average_score >= 55: band = 5.5
    elif average_score >= 50: band = 5.0
    else: band = 4.5
    
    return {
        "estimated_band_score": band,
        "component_scores": {
            "fluency_score": round(fluency_score),
            "vocabulary_score": round(vocab_score),
            "grammar_score": round(grammar_score),
            "pronunciation_score": round(pron_score)
        }
    }