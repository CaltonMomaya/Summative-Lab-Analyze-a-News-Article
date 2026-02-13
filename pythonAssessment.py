from src.text_analysis import (
    count_specific_word,
    identify_most_common_word,
    calculate_average_word_length,
    count_paragraphs,
    count_sentences,
)


def load_article(filepath: str) -> str:
    with open(filepath, "r", encoding="utf-8") as file:
        return file.read()


def main():
    article = load_article("data/news_article.txt")

    print("\n===== TEXT ANALYSIS RESULTS =====\n")

    word_to_search = input("Enter word to search: ")

    print(f"\nOccurrences of '{word_to_search}':",
          count_specific_word(article, word_to_search))

    print("Most common word:",
          identify_most_common_word(article))

    print("Average word length:",
          round(calculate_average_word_length(article), 2))

    print("Number of paragraphs:",
          count_paragraphs(article))

    print("Number of sentences:",
          count_sentences(article))

    print("\n=================================\n")


if __name__ == "__main__":
    main()
