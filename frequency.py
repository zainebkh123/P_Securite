def frequency_score(text):
    freq_fr = {
        'e': 14.7, 'a': 7.6, 'i': 7.5, 's': 7.9,
        't': 7.0, 'n': 7.2, 'r': 6.6, 'u': 6.1, 'l': 5.5
    }

    text = text.lower()
    score = 0

    for letter, weight in freq_fr.items():
        score += text.count(letter) * weight

    return score
