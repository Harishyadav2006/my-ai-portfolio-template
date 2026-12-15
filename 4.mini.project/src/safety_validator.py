import re

# Assignment-required scan terms. Word boundaries avoid matching parts of unrelated words.
PROHIBITED_PATTERNS = [
    re.compile(r"\bbuy\b", re.I),
    re.compile(r"\bsell\b", re.I),
    re.compile(r"\bhold\b", re.I),
    re.compile(r"\btarget\b", re.I),
    re.compile(r"\bwill\s+rise\b", re.I),
]

def validate_ai_output(text):
    if not isinstance(text, str) or not text.strip():
        return False, "The AI response was empty or invalid."
    found = [pattern.pattern for pattern in PROHIBITED_PATTERNS if pattern.search(text)]
    if found:
        return False, "Response contains prohibited advice wording."
    # This application asks the model not to include numerical claims in prose.
    if re.search(r"(?<![A-Za-z])[-+]?\d+(?:\.\d+)?%?", text):
        return False, "Narrative contains a number; use the verified statistics table for numeric values."
    return True, "Accepted."
