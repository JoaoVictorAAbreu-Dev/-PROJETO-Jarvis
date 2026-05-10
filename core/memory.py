import json
from pathlib import Path

MEMORY_PATH = Path("data/memory.json")


def load_memory():
    if not MEMORY_PATH.exists():
        return []

    with open(MEMORY_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def save_memory(memory):
    with open(MEMORY_PATH, "w", encoding="utf-8") as f:
        json.dump(memory, f, indent=4, ensure_ascii=False)


def add_memory(role, content):
    memory = load_memory()
    memory.append({
        "role": role,
        "content": content
    })

    save_memory(memory)