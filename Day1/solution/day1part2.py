## This part is easier. We can use the same logic as part 1, but instead of most frequent numbers, we will look for the least freuquent 3 numbers.
from pathlib import Path

def solve_part2(input_data):

    import collections
    data = [int(line.strip()) for line in input_data] # line for line, strip the whitespace and convert to int list
    counter = collections.Counter(data) 

    # in order to get the least common elements, we can use the most_common method and slice the last 3 elements
    # unfortunately we dont have a built in method to get the least common elements, so we will use the most_common method and slice the last 3 elements
    least_three = counter.most_common()[:-4:-1]

    product = 1
    for number, _ in least_three: # Multiply the three least common numbers together to get the final product
        product *= number
    return product

def main():
    input_file_path = Path(__file__).parent.parent / "input.txt"
    with open(input_file_path, "r") as file:
        input_data = file.readlines() 
    result = solve_part2(input_data)
    print(f"The solution is: {result}")

if __name__ == "__main__":
    main()