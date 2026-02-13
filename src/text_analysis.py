import re
from collections import Counter


def count_specific_word(text: str, search_word: str) -> int:
    if not text or not search_word:
        return 0

    words = re.findall(r"\b\w+\b", text.lower())
    return words.count(search_word.lower())


def identify_most_common_word(text: str):
    if not text.strip():
        return None

    words = re.findall(r"\b\w+\b", text.lower())
    word_counts = Counter(words)
    most_common = word_counts.most_common(1)

    return most_common[0][0] if most_common else None


def calculate_average_word_length(text: str) -> float:
    if not text.strip():
        return 0.0

    words = re.findall(r"\b\w+\b", text)
    total_length = sum(len(word) for word in words)

    return total_length / len(words) if words else 0.0


def count_paragraphs(text: str) -> int:
    if not text.strip():
        return 1

    paragraphs = [p for p in text.split("\n\n") if p.strip()]
    return len(paragraphs)


def count_sentences(text: str) -> int:
    if not text.strip():
        return 1

    sentences = re.findall(r"[.!?]", text)
    return len(sentences)
