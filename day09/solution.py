import math
from collections import Counter

CORPUS = [
    ("refund my payment please charge", "billing"),
    ("payment failed card charge declined", "billing"),
    ("where is my package shipping delay", "shipping"),
    ("package not delivered shipping late", "shipping"),
]


def tokenize(text):
    """Lowercase, split on non-alphanumeric characters; return list of tokens."""
    normalized = "".join(
        char if char.isalnum() else " " for char in text.lower()
    )
    return normalized.split()


def _document_frequencies(tokenized_corpus):
    return Counter(term for tokens in tokenized_corpus for term in set(tokens))


def _weights(tokens, document_frequencies, corpus_size):
    counts = Counter(tokens)
    weights = {}
    for term in sorted(counts):
        tf = counts[term] / len(tokens)
        idf = math.log((1 + corpus_size) / (1 + document_frequencies[term])) + 1
        weights[term] = round(tf * idf, 4)
    return weights


def tfidf(doc, corpus_texts):
    """Return {term: round(tf*idf, 4)} for terms in doc, terms sorted.
    tf = count/total_tokens; idf = log((1+N)/(1+df)) + 1 over corpus_texts."""
    tokenized_corpus = [tokenize(text) for text in corpus_texts]
    frequencies = _document_frequencies(tokenized_corpus)
    return _weights(tokenize(doc), frequencies, len(tokenized_corpus))


def cosine(a, b):
    """Cosine similarity of two tf-idf dict vectors, round(.,4); 0.0 if either is empty."""
    norm_a = math.hypot(*a.values())
    norm_b = math.hypot(*b.values())
    if not norm_a or not norm_b:
        return 0.0

    dot_product = sum(weight * b.get(term, 0.0) for term, weight in a.items())
    return round(dot_product / (norm_a * norm_b), 4)


def classify(doc, labeled_corpus):
    """Return the label of the most similar training ticket, breaking ties alphabetically."""
    tokenized_corpus = [tokenize(text) for text, _ in labeled_corpus]
    frequencies = _document_frequencies(tokenized_corpus)
    corpus_size = len(tokenized_corpus)
    query = _weights(tokenize(doc), frequencies, corpus_size)
    ranked = (
        (-cosine(query, _weights(tokens, frequencies, corpus_size)), label)
        for tokens, (_, label) in zip(tokenized_corpus, labeled_corpus)
    )
    return min(ranked, default=(0.0, ""))[1]
