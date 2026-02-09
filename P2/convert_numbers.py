"""
Module for converting numbers to hexadecimal and binary formats.
"""
import sys
import time

def main():
    """
    Main function to read numbers from file and convert them to hex and binary.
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

            with open('ConvertionResults.txt', 'w', encoding='utf-8') as file:
                for number in numbers:
                    hex_value = convert_to_hex(number)
                    bin_value = convert_to_bin(number)
                    file.write(f"{number} as hexadecimal: {hex_value}, as binary: {bin_value}\n")
                    print(f"{number} as hexadecimal: {hex_value}, as binary: {bin_value}")

                elapsed_time = time.time() - start_time
                print(f"elapsed_time: {elapsed_time}")
                file.write(f"elapsed_time: {elapsed_time}\n")

                elapsed_time = time.time() - start_time
                print(f"elapsed_time: {elapsed_time}")
                file.write(f"elapsed_time: {elapsed_time}\n")
    except FileNotFoundError:
        print("Error file not found")
        elapsed_time = time.time() - start_time
        print(f"elapsed_time: {elapsed_time}")

def convert_to_hex(number):
    """
    Convert a number to its hexadecimal representation.

    Args:
        number: The number to convert

    Returns:
        String representation of the number in hexadecimal
    """
    letters = ['A','B','C','D','E','F']
    not_completed = True
    final_result = ''
    actual_number = int(abs(number))
    if actual_number == 0:
        return "0"
    while not_completed:
        remainder = actual_number % 16
        if remainder > 9:
            remainder = letters[remainder - 10]
        else:
            remainder = str(remainder)
        final_result += remainder
        actual_number = actual_number // 16
        not_completed = actual_number != 0
    return final_result[::-1]

def convert_to_bin(number):
    """
    Convert a number to its binary representation.

    Args:
        number: The number to convert

    Returns:
        String representation of the number in binary
    """
    not_completed = True
    final_result = ''
    actual_number = int(abs(number))
    if actual_number == 0:
        return "0"
    while not_completed:
        remainder = actual_number % 2
        final_result += str(remainder)
        actual_number = actual_number // 2
        not_completed = actual_number != 0
    return final_result[::-1]


if __name__ == "__main__":
    main()
