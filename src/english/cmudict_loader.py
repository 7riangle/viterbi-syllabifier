
"""Small helper to load CMUdict-style pronunciation lexicons.

This is a simple, robust loader for demo purposes. It expects lines like:

    WORD  W ER1 D
    STRAND  S T R AE1 N D

It:
- skips comment lines starting with ';;;'
- splits orthography and phones on whitespace
- strips stress digits from phones (e.g. AH0 -> AH)

You can easily adapt this to your local CMUdict format.
"""

from typing import Dict, List
import re

STRESS_DIGITS_RE = re.compile(r"[0-9]$")


def strip_stress(phone: str) -> str:
    return STRESS_DIGITS_RE.sub("", phone)


def load_cmudict(path: str) -> Dict[str, List[str]]:
    lex: Dict[str, List[str]] = {}
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith(";;;"):
                continue
            parts = line.split()
            if len(parts) < 2:
                continue
            word = parts[0]
            phones_raw = parts[1:]
            phones = [strip_stress(p) for p in phones_raw]
            lex[word] = phones
    return lex
