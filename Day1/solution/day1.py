from pathlib import Path

def solve_puzzle(input_data):
    #This function takes a list of strings as input, where each string represents a number. It counts the frequency of each number and returns the product of the three most frequent numbers. 
    frequency_dict = {} # A dictionary to store the frequency of each number

    for line in input_data: # Read each line from the input data
        number = int(line.strip()) # Convert the line to an integer, because the input is expected to be a list of numbers
        if number in frequency_dict: # If the number is already in the dictionary, increment its frequency
            frequency_dict[number] += 1 
        else: # If the number is not in the dictionary, add it with a frequency of 1
            frequency_dict[number] = 1

    sorted_numbers = sorted(frequency_dict.items(), key=lambda x: x[1], reverse=True) # Sort the numbers based on their frequency in descending order
    most_frequent_three = sorted_numbers[:3] # Get the three most frequent numbers

    product = 1 
    for number in most_frequent_three:
        product *= number[0] # Multiply the three most frequent numbers together to get the final product

    return product

def solve_puzzle2(input_data): # easy way to solve the puzzle using collections.Counter
    # This function uses collections.Counter to efficiently count the frequency of elements in a list.
    import collections # collections is a built in python module to efficently count the frequency of elements in a list
    data = [int(line.strip()) for line in input_data] # line for line, strip the whitespace and convert to int list
    counter = collections.Counter(data) # collections.Counter creates a dictionary where the keys are the unique elements in the list and the values are their counts
    top_three = counter.most_common(3) # Get the three most common elements in the list along with their counts
    product = 1
    for number, _ in top_three: # Multiply the three most common numbers together to get the final product
        product *= number
    return product


def main():
    input_file_path = Path(__file__).parent.parent / "input.txt"
    with open(input_file_path, "r") as file:
        input_data = file.readlines() 
    result = solve_puzzle(input_data)
    result2 = solve_puzzle2(input_data)
    print(f"The solution is: {result}")
    print(f"The solution is: {result2}")

if __name__ == "__main__":
    main()
