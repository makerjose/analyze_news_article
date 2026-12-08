# Analyze a news article: word frequency, length, paragraphs, and sentences.

import re
from collections import Counter


def _normalized_words(text):
    # Return lowercase words with punctuation and special characters removed.
    #
    # Tokens that contain only punctuation are dropped. Hyphenated tokens stay
    # one word; the hyphen is not included in the word.
    words = []
    for token in text.split():
        cleaned = re.sub(r"[^A-Za-z0-9]", "", token) 
        if cleaned:
            words.append(cleaned.lower())
    return words


def count_specific_word(text, word):
    # Count how many times ``word`` appears in ``text``.
    #
    # Matching is case-insensitive and ignores punctuation attached to words.
    # Returns 0 when the word is absent or either argument has no letters or digits.
    if not text or not word: # if the text or word is empty, return 0
        return 0
    target = re.sub(r"[^A-Za-z0-9]", "", word).lower()
    if not target: # if the target is empty, return 0
        return 0
    return sum(1 for token in _normalized_words(text) if token == target)


def identify_most_common_word(text):
    # Return the most common word in ``text``, or None if ``text`` is empty.
    #
    # Comparison is case-insensitive. When several words share the highest
    # count, the one that appears first in the article is returned.
    if text == "": # if the text is empty, return None
        return None
    words = _normalized_words(text)
    if not words: # if the words are empty, return None
        return None
    counts = Counter(words)
    top_count = max(counts.values())
    for token in words:
        if counts[token] == top_count:
            return token    
    return None


def calculate_average_word_length(text):
    # Return the average word length as a float.
    #
    # Punctuation and special characters are excluded from each word's length.
    # An empty string, or text with no words, returns 0.
    if text == "":
        return 0.0
    words = _normalized_words(text)
    if not words:
        return 0.0
    return sum(len(word) for word in words) / len(words) 


def count_paragraphs(text):
    # Count paragraphs separated by one or more blank lines.
    #
    # An empty string counts as one paragraph.
    if text == "":
        return 1
    normalized = text.replace("\r\n", "\n").replace("\r", "\n")
    blocks = re.split(r"\n\s*\n", normalized) # split the text into blocks using the newline character
    count = sum(1 for block in blocks if block.strip()) # count the number of blocks
    return count if count else 1


def count_sentences(text):
    # Count sentences ending in periods, exclamation marks, or question marks.
    #
    # A run of terminators such as "?!" or "..." ends a single sentence.
    # An empty string counts as one sentence. Text with no terminator counts
    # as one sentence when it still contains words or other characters.
    if text == "":
        return 1
    parts = re.split(r"[.!?]+", text) # split the text into parts using the period, exclamation mark, or question mark
    count = sum(1 for part in parts if part.strip()) # count the number of parts
    return count if count else 1


def _read_article():
    # Read a multi-line article until a line that is only END.
    print("News Article Analyzer")
    print("=====================")
    print("Paste the article below. Separate paragraphs with a blank line.")
    print("Type END on a line by itself when you are finished.")
    print()
    lines = []
    while True: # read the article until the user enters END
        try:
            line = input() # read the line
        except EOFError:
            break # if the user enters EOF, break the loop
        if line.strip() == "END": # if the line is END, break the loop
            break
        lines.append(line) # add the line to the list
    return "\n".join(lines)


def main():
    # Prompt for an article and a search word, then print the analysis.
    article = _read_article() # read the article
    print()
    word = input("Enter the word to count: ").strip() # read the word to count

    word_count = count_specific_word(article, word)
    most_common = identify_most_common_word(article) # identify the most common word
    average_length = calculate_average_word_length(article) # calculate the average word length
    paragraph_count = count_paragraphs(article) # count the number of paragraphs
    sentence_count = count_sentences(article) # count the number of sentences

    print()
    print("Results")
    print("-------")
    if word: # if the word is not empty, print the word count
        print(f'The word "{word}" appears {word_count} time(s).')
    else:
        print(f"The word count is {word_count}.")
    if most_common is None: # if the most common word is None, print none
        print("Most common word: none")
    else: # if the most common word is not None, print the most common word
        print(f"Most common word: {most_common}")
    print(f"Average word length: {average_length:.2f} characters")
    print(f"Number of paragraphs: {paragraph_count}") # print the number of paragraphs
    print(f"Number of sentences: {sentence_count}") # print the number of sentences 


if __name__ == "__main__":
    main()
