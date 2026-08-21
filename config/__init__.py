import os
import yaml
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

CONFIG_DIR = Path(__file__).parent
SETTINGS_FILE = CONFIG_DIR / "settings.yaml"

def load_settings() -> dict:
    if not SETTINGS_FILE.exists():
        raise FileNotFoundError(f"Configuration file not found at {SETTINGS_FILE}")
    
    with open(SETTINGS_FILE, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

SETTINGS = load_settings()

# Resolve provider configuration dynamically
LLM_CONFIG = SETTINGS.get("llm", {})
ACTIVE_PROVIDER = LLM_CONFIG.get("provider", "openrouter").lower()

if ACTIVE_PROVIDER == "openai":
    LLM_API_KEY = os.getenv("OPENAI_API_KEY", "")
    LLM_BASE_URL = LLM_CONFIG.get("openai", {}).get("base_url", "https://api.openai.com/v1")
    LLM_MODEL = LLM_CONFIG.get("openai", {}).get("model", "gpt-4o-mini")
else:
    LLM_API_KEY = os.getenv("OPENROUTER_API_KEY", "")
    LLM_BASE_URL = LLM_CONFIG.get("openrouter", {}).get("base_url", "https://openrouter.ai/api/v1")
    LLM_MODEL = LLM_CONFIG.get("openrouter", {}).get("model", "google/gemma-2-9b-it:free")

LLM_TEMPERATURE = LLM_CONFIG.get("temperature", 0.2)
LLM_MAX_TOKENS = LLM_CONFIG.get("max_tokens", 1024)