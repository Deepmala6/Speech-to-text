import re

_NUM_WORDS = {
    "zero": 0, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5,
    "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10, "eleven": 11,
    "twelve": 12, "thirteen": 13, "fourteen": 14, "fifteen": 15,
    "sixteen": 16, "seventeen": 17, "eighteen": 18, "nineteen": 19,
    "twenty": 20, "thirty": 30, "forty": 40, "fifty": 50, "sixty": 60,
    "seventy": 70, "eighty": 80, "ninety": 90
}

_SCALES = {"hundred": 100, "thousand": 1000, "million": 1000000}

def convert_numbers(text):
    """Convert spoken numbers to numeric form."""
    if not text or not isinstance(text, str):
        return text
    
    s = text.lower().replace("-", " ").replace(",", " ")
    tokens = [t for t in re.split(r"\s+", s) if t and t != "and"]
    
    if not tokens:
        return text
    
    if "point" in tokens:
        idx = tokens.index("point")
        int_part = convert_numbers(" ".join(tokens[:idx]))
        frac_tokens = tokens[idx+1:]
        frac_str = "".join(str(_NUM_WORDS.get(t, t)) for t in frac_tokens)
        try:
            return float(f"{int(int_part)}.{frac_str}")
        except:
            return text
    
    current = result = 0
    for token in tokens:
        if token in _NUM_WORDS:
            current += _NUM_WORDS[token]
        elif token in _SCALES:
            current = max(1, current) * _SCALES[token]
            result += current
            current = 0
        else:
            try:
                return int(token)
            except:
                return text
    
    total = result + current
    return int(total) if isinstance(total, int) or (isinstance(total, float) and total.is_integer()) else total

_CORRECTIONS = {
    "asprin": "aspirin",
    "amoxycillin": "amoxicillin",
    "paracetemol": "paracetamol",
}

def correct_spelling(text):
    """Apply spelling corrections."""
    if not text:
        return text
    
    parts = []
    for tok in text.split():
        parts.append(_CORRECTIONS.get(tok.lower(), tok))
    return " ".join(parts)

def post_process_text(recognized_text):
    """
    Post-process: convert numbers and fix spelling.
    Example: "paracetamol five hundred milligrams" -> "paracetamol 500 milligrams"
    """
    if not recognized_text:
        return ""
    
    tokens = recognized_text.split()
    out = []
    i = 0
    
    while i < len(tokens):
        j = i
        run = []
        
        # Gather contiguous number words
        while j < len(tokens) and (
            tokens[j].lower() in _NUM_WORDS or 
            tokens[j].lower() in _SCALES or 
            tokens[j].lower() == "point" or 
            re.match(r"^\d+$", tokens[j])
        ):
            run.append(tokens[j])
            j += 1
        
        if run:
            conv = convert_numbers(" ".join(run))
            if isinstance(conv, (int, float)):
                out.append(str(conv))
                i = j
                continue
        
        # Apply spelling correction
        corrected = _CORRECTIONS.get(tokens[i].lower(), tokens[i])
        out.append(corrected)
        i += 1
    
    return " ".join(out)
