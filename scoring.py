def load_stopwords():
    return [
        "le", "la", "les", "un", "une", "de", "des", "et",
        "est", "que", "pour", "dans", "pas", "plus", "en",
        "sur", "avec", "ce", "qui"
    ]


def score_text(text):
    stopwords = load_stopwords()
    words = text.lower().split()

    score = 0

    # Critère 1 : mots français fréquents
    for w in words:
        if w in stopwords:
            score += 2

    # Critère 2 : mots de taille raisonnable
    for w in words:
        if 3 <= len(w) <= 8:
            score += 1

    # Critère 3 : proportion de voyelles
    vowels = "aeiouy"
    vowel_count = sum(1 for c in text.lower() if c in vowels)
    if len(text) > 0:
        vowel_ratio = vowel_count / len(text)
        if vowel_ratio > 0.3:
            score += 3

    return score
