"""
Module for computing statistical measures from numerical data in files.

This module provides functionality to read numbers from a file and calculate
statistical measures including median, mean, mode, variance, and standard deviation.
"""
import sys
import time

def main():
    """
    Main function to process statistical calculations from a file.

    Reads numbers from a file specified as command line argument,
    calculates various statistics, and writes results to file and console.
    """
    start_time = time.time()
    #file name at argument 1
    file_name = sys.argv[1]

    # Open the file for reading
    try:
        with open(file_name, 'r', encoding='utf-8') as file:
            # Read all lines and convert them to floats
            numbers = []
            for line in file:
                try:
                    number = float(line)
                    numbers.append(number)
                except ValueError:
                    print("Wrong value read, skipping value")

            # Calculate the median, mean, mode, standard deviation and variance.
            median = calculate_median(numbers)
            mean = calculate_mean(numbers)
            mode = calculate_mode(numbers)
            variance = calculate_variance(numbers)
            standard_deviation = calculate_standard_deviation(numbers)

            #Prints the results
            print(f"median: {median}")
            print(f"mean: {mean}")
            print(f"mode: {mode}")
            print(f"variance: {variance}")
            print(f"standard_deviation: {standard_deviation}")

            elapsed_time = time.time() - start_time
            # write results
            with open('StatisticsResults.txt', 'w', encoding='utf-8') as file:
                file.write(f"median: {median}\n")
                file.write(f"mean: {mean}\n")
                file.write(f"mode: {mode}\n")
                file.write(f"variance: {variance}\n")
                file.write(f"standard_deviation: {standard_deviation}\n")
                file.write(f"elapsed_time: {elapsed_time}\n")

            print(f"elapsed_time: {elapsed_time}")
    except FileNotFoundError:
        print("Error file not found")
        elapsed_time = time.time() - start_time
        print(f"elapsed_time: {elapsed_time}")

def calculate_median(numbers):
    """
    Calculate the median value of a list of numbers.

    Args:
        numbers (list): List of numerical values

    Returns:
        float: The median value
    """
    numbers.sort()
    n = len(numbers)
    if n % 2 == 0:
        pos = n // 2
        return (numbers[pos - 1] + numbers[pos]) / 2
    pos = n // 2
    return numbers[pos]

def calculate_mean(numbers):
    """
    Calculate the arithmetic mean of a list of numbers.

    Args:
        numbers (list): List of numerical values

    Returns:
        float: The arithmetic mean
    """
    av = 0
    for number in numbers:
        av += number
    av = av / len(numbers)
    return av

def calculate_mode(numbers):
    """
    Calculate the mode (most frequent value) of a list of numbers.

    Args:
        numbers (list): List of numerical values

    Returns:
        float or None: The mode value, or None if list is empty
    """
    if not numbers:
        return None
    count = 0
    most_frequent = None
    for number in numbers:
        if numbers.count(number) > count:
            count = numbers.count(number)
            most_frequent = number
    return most_frequent

def calculate_variance(numbers):
    """
    Calculate the variance of a list of numbers.

    Args:
        numbers (list): List of numerical values

    Returns:
        float: The variance
    """
    variance = 0
    mean = calculate_mean(numbers)
    for number in numbers:
        variance += ((number - mean) ** 2)

    if variance != 0:
        return variance / len(numbers)
    return variance

def calculate_standard_deviation(numbers):
    """
    Calculate the standard deviation of a list of numbers.

    Args:
        numbers (list): List of numerical values

    Returns:
        float: The standard deviation
    """
    variance = calculate_variance(numbers)
    return variance ** 0.5

if __name__ == "__main__":
    main()
