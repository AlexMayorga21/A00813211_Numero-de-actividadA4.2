"""
Module for counting word frequencies in text files.

This module provides functionality to read a text file, count the frequency
of each word, and output the results both to the console and to a file.
"""
import sys
import time


def main():
    """
    Main function to process word count from a file.

    Reads a file specified as command line argument, counts word frequencies,
    displays results on screen, and writes them to a results file.
    """
    start_time = time.time()

    if len(sys.argv) != 2:
        print("Usage: python wordCount.py fileWithData.txt")
        return

    file_name = sys.argv[1]

    try:
        with open(file_name, 'r', encoding='utf-8') as file:
            content = file.read()

            word_counts = count_words(content)

            sorted_words = sort_word_counts(word_counts)

            # Display results on screen
            print("Word Frequency Count:")
            print("-" * 30)
            for word, count in sorted_words:
                print(f"{word}: {count}")

            elapsed_time = time.time() - start_time
            print(f"elapsed_time: {elapsed_time}")

            # Write results to file
            write_results_to_file(sorted_words, elapsed_time)

    except FileNotFoundError:
        print(f"Error: File '{file_name}' not found")
        elapsed_time = time.time() - start_time
        print(f"elapsed_time: {elapsed_time}")
    except IOError:
        print(f"Error: Cannot read file '{file_name}'")
        elapsed_time = time.time() - start_time
        print(f"elapsed_time: {elapsed_time}")


def count_words(text):
    """
    Count the frequency of each word in the given text.

    Args:
        text (str): The text to analyze

    Returns:
        dict: Dictionary mapping words to their frequencies
    """
    text = text.lower()

    words = extract_words(text)

    word_counts = {}
    for word in words:
        if word:  # Skip empty strings
            if word in word_counts:
                word_counts[word] += 1
            else:
                word_counts[word] = 1

    return word_counts


def extract_words(text):
    """
    Extract words from text by splitting on non-alphanumeric characters.

    Args:
        text (str): The text to extract words from

    Returns:
        list: List of words found in the text
    """
    words = []
    current_word = ""

    for char in text:
        if is_alphanumeric(char):
            current_word += char
        else:
            if current_word:
                words.append(current_word)
                current_word = ""

    if current_word:
        words.append(current_word)

    return words


def is_alphanumeric(char):
    """
    Check if a character is alphanumeric (letter or digit).

    Args:
        char (str): The character to check

    Returns:
        bool: True if the character is alphanumeric, False otherwise
    """
    return ('a' <= char <= 'z') or ('A' <= char <= 'Z') or ('0' <= char <= '9')


def sort_word_counts(word_counts):
    """
    Sort word counts alphabetically by word.

    Args:
        word_counts (dict): Dictionary of word frequencies

    Returns:
        list: List of tuples (word, count) sorted alphabetically by word
    """
    word_list = []
    for word, count in word_counts.items():
        word_list.append((word, count))

    n = len(word_list)
    for i in range(n):
        for j in range(0, n - i - 1):
            if word_list[j][0] > word_list[j + 1][0]:
                word_list[j], word_list[j + 1] = word_list[j + 1], word_list[j]

    return word_list


def write_results_to_file(sorted_words, elapsed_time):
    """
    Write word count results to a file.

    Args:
        sorted_words (list): List of tuples (word, count) sorted alphabetically
        elapsed_time (float): Time elapsed during processing
    """
    try:
        with open('WordCountResults.txt', 'w', encoding='utf-8') as file:
            file.write("Word Frequency Count:\n")
            file.write("-" * 30 + "\n")
            for word, count in sorted_words:
                file.write(f"{word}: {count}\n")
            file.write(f"elapsed_time: {elapsed_time}\n")
        print("Results written to WordCountResults.txt")
    except IOError:
        print("Error: Cannot write to WordCountResults.txt")


if __name__ == "__main__":
    main()
