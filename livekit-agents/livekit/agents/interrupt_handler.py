# agents/interrupt_handler.py

import os
import logging

IGNORED_WORDS = set(os.getenv("IGNORED_WORDS", "uh,umm,hmm,haan").split(","))
CONFIDENCE_THRESHOLD = float(os.getenv("CONFIDENCE_THRESHOLD", 0.6))

logger = logging.getLogger("InterruptHandler")

def is_filler_only(transcript: str) -> bool:
    words = transcript.lower().strip().split()
    return all(word in IGNORED_WORDS for word in words)

def should_ignore(transcript: str, confidence: float, agent_speaking: bool) -> bool:
    if confidence < CONFIDENCE_THRESHOLD:
        logger.debug(f"Ignored due to low confidence: {transcript}")
        return True

    if agent_speaking and is_filler_only(transcript):
        logger.info(f"[IGNORED FILLER] {transcript}")
        return True

    return False

def should_interrupt(transcript: str, confidence: float, agent_speaking: bool) -> bool:
    if not agent_speaking:
        return False

    if confidence >= CONFIDENCE_THRESHOLD and not is_filler_only(transcript):
        logger.info(f"[VALID INTERRUPT] {transcript}")
        return True

    return False
