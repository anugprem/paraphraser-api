import random

def paraphrase_text(text):
    synonyms = {
        "many": "numerous",
        "people": "individuals",
        "important": "significant",
        "big": "large",
        "small": "tiny",
        "happy": "joyful",
        "sad": "unhappy",
        "smart": "intelligent",
        "think": "believe",
        "make": "create",
        "animals": "creatures"
    }

    words = text.split()
    replaced = " ".join([synonyms.get(w.lower(), w) for w in words])
    reverse_sentence = " ".join(reversed(words))
    elaborated = text + " This basically means the same but expressed in another way."
    passive = "It can be said that " + text.lower()
    summary = "In simple terms: " + text

    return random.choice([
        replaced,
        reverse_sentence,
        elaborated,
        passive,
        summary
    ])
