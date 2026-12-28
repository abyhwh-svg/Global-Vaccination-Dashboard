"""Display-only country labels, derived from ISO alpha-3 / alpha-2 codes and ICU locale data.

Unknown codes and unsupported locale names deliberately retain the source value.
"""
from functools import lru_cache
from pathlib import Path
import json

@lru_cache(maxsize=1)
def _names():
    return json.loads(Path(__file__).with_name('country_names.json').read_text(encoding='utf-8'))['names']

def display_country(name, code, locale):
    """Keep a stable ISO code alongside each localized name; never alter source data."""
    if not isinstance(code, str) or locale == 'en':
        return name
    code = code.strip().upper()
    translated = _names().get(locale, {}).get(code)
    return f'{translated} ({code})' if translated else name

def build_country_index(pairs):
    """Use only unique, unambiguous observed name/code pairs."""
    matches = {}
    for name, code in pairs:
        if isinstance(name, str) and isinstance(code, str):
            code = code.strip().upper()
            if len(code) == 3 and code.isascii() and code.isalpha():
                matches.setdefault(name, set()).add(code)
    return {name: next(iter(codes)) for name, codes in matches.items() if len(codes)==1}
