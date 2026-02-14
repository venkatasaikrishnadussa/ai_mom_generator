import re
from typing import List
import logging

def extract_placeholders(template_html: str) -> List[str]:
    """
    Extracts all unique placeholders (surrounded by double curly braces) from the template HTML.
    Returns a list of placeholder names (without curly braces).
    """
    logging.info(f"[TEMPLATE] First 200 chars: {template_html[:200]}")
    pattern = r"\{\{\s*(.*?)\s*\}\}"
    placeholders = list(set(re.findall(pattern, template_html)))
    logging.info(f"[TEMPLATE] Extracted placeholders: {placeholders}")
    return placeholders 