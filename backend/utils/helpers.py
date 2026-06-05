import os
import uuid
import hashlib
from datetime import datetime
from typing import Any, Dict

def generate_unique_filename(original_name: str) -> str:
    ext = os.path.splitext(original_name)[1].lower()
    unique = uuid.uuid4().hex
    return f"{unique}{ext}"

def format_file_size(size_bytes: int) -> str:
    if size_bytes < 1024: return f"{size_bytes} B"
    elif size_bytes < 1024**2: return f"{size_bytes/1024:.1f} KB"
    elif size_bytes < 1024**3: return f"{size_bytes/1024**2:.1f} MB"
    return f"{size_bytes/1024**3:.1f} GB"

def sanitize_filename(filename: str) -> str:
    import re
    name = re.sub(r'[<>:"/\\|?*]', '_', filename)
    return name[:200]

def format_datetime(dt_str: str) -> str:
    try:
        dt = datetime.fromisoformat(str(dt_str))
        return dt.strftime("%b %d, %Y %I:%M %p")
    except Exception:
        return str(dt_str)

def truncate_text(text: str, max_length: int = 200) -> str:
    return text[:max_length] + '...' if len(text) > max_length else text

def safe_eval_list(list_str: str) -> list:
    try:
        result = eval(list_str)
        return result if isinstance(result, list) else []
    except Exception:
        return []

def calculate_percentage_change(old_val: float, new_val: float) -> float:
    if old_val == 0:
        return 0.0
    return round(((new_val - old_val) / old_val) * 100, 2)

def get_score_color(score: float) -> str:
    if score >= 80: return '#28a745'
    elif score >= 60: return '#ffc107'
    elif score >= 40: return '#fd7e14'
    return '#dc3545'

def get_score_emoji(score: float) -> str:
    if score >= 80: return '🌟'
    elif score >= 60: return '✅'
    elif score >= 40: return '⚠️'
    return '❌'