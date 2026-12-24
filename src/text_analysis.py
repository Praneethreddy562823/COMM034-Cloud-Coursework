import re
from collections import Counter
from pathlib import Path
from statistics import mean, median, pstdev


# Stop words specified in the COMM034 coursework
STOP_WORDS = {
    "i", "me", "my", "myself", "we", "our", "ours", "ourselves",
    "you", "your", "yours", "yourself", "yourselves", "he", "him",
    "his", "himself", "she", "her", "hers", "herself", "it", "its",
    "itself", "they", "them", "their", "theirs", "themselves",
    "what", "which", "who", "whom", "this", "that", "these", "those",
    "am", "is", "are", "was", "were", "be", "been", "being",
    "have", "has", "had", "having", "do", "does", "did", "doing",
    "a", "an", "the", "and", "but", "if", "or", "because", "as",
    "until", "while", "of", "at", "by", "for", "with", "about",
    "against", "between", "into", "through", "during", "before",
    "after", "above", "below", "to", "from", "up", "down", "in",
    "out", "on", "off", "over", "under", "again", "further", "then",
    "once", "here", "there", "when", "where", "why", "how", "all",
    "any", "both", "each", "few", "more", "most", "other", "some",
    "such", "no", "nor", "not", "only", "own", "same", "so",
    "than", "too", "very", "s", "t", "can", "will", "just", "don",
    "should", "now"
}


def read_text_file(filename):
    """Read a UTF-8 text file and return its contents."""
    return Path(filename).read_text(encoding="utf-8")


def tokenize(text):
    """Convert text into lowercase words."""
    return re.findall(r"[A-Za-z]+(?:['’][A-Za-z]+)?", text.lower())

def word_frequency(filename):
    """
    Return the 50 most frequent words,
    excluding the specified stop words.
    """
    text = read_text_file(filename)

    words = tokenize(text)

    filtered_words = [
        word for word in words
        if word not in STOP_WORDS
    ]

    frequencies = Counter(filtered_words)

    return frequencies.most_common(50)


def sentence_start_words(filename):
    """
    Return the 30 most frequent words
    used to start sentences.
    """
    text = read_text_file(filename)

    sentences = re.split(r'(?<=[.!?])\s+', text.strip())

    start_words = []

    for sentence in sentences:
        words = tokenize(sentence)

        if words:
            start_words.append(words[0])

    frequencies = Counter(start_words)

    return frequencies.most_common(30)


def sentence_length_statistics(filename):
    """
    Calculate the mean, median and population
    standard deviation of sentence lengths.
    """
    text = read_text_file(filename)

    sentences = re.split(r'(?<=[.!?])\s+', text.strip())

    sentence_lengths = []

    for sentence in sentences:
        words = tokenize(sentence)

        if words:
            sentence_lengths.append(len(words))

    if not sentence_lengths:
        return {
            "mean": None,
            "median": None,
            "standard_deviation": None
        }

    return {
        "mean": mean(sentence_lengths),
        "median": median(sentence_lengths),
        "standard_deviation": pstdev(sentence_lengths)
    }