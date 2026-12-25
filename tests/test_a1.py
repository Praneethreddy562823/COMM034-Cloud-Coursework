
from src.text_analysis import (
    word_frequency,
    sentence_start_words,
    sentence_length_statistics
)


def main():
    filename = "data/sample.txt"

    print("\n1. TOP 50 WORD FREQUENCIES")
    print(word_frequency(filename))

    print("\n2. TOP 30 SENTENCE START WORDS")
    print(sentence_start_words(filename))

    print("\n3. SENTENCE LENGTH STATISTICS")
    print(sentence_length_statistics(filename))


if __name__ == "__main__":
    main()
