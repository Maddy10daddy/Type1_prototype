"""Configuration file for the Question Variation Generator."""
import os
from dotenv import load_dotenv

load_dotenv()

# API Configuration
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# Model Configuration
MODEL_NAME = "gemini-2.0-flash-exp"

# Scoring Threshold
SCORE_THRESHOLD = 9.2  # Out of 10

# Maximum retry attempts
MAX_RETRIES = 3

# Paths
INPUT_DIR = "input"
OUTPUT_DIR = "output"
SUCCESSFUL_VARIATIONS_DIR = "output/successful_variations"
FAILED_VARIATIONS_DIR = "output/failed_variations"
PROMPTS_DIR = "prompts"
