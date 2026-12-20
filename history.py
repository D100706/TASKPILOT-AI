import json
from pathlib import Path

HISTORY_FILE = Path(__file__).parent / "execution_history.json"

def load_history():
    if not HISTORY_FILE.exists():
        return []
    try:
        return json.loads(HISTORY_FILE.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return []

def save_history(item):
    history = load_history()
    history.append(item)
    HISTORY_FILE.write_text(json.dumps(history, indent=2, ensure_ascii=False), encoding="utf-8")

def clear_history():
    HISTORY_FILE.write_text("[]", encoding="utf-8")
