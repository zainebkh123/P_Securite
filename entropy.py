import math

def entropy_score(text):
    if not text:
        return 0

    text = text.lower()
    length = len(text)
    freq = {}

    for c in text:
        if c.isalpha():
            freq[c] = freq.get(c, 0) + 1

    entropy = 0
    for count in freq.values():
        p = count / length
        entropy -= p * math.log2(p)

    # On inverse pour favoriser faible entropie
    return -entropy
