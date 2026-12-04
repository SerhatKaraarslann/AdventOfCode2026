from pathlib import Path

# Today's problem is a string pattern matching challenge to find shortest repeating barcodes. I'm happy to see such a problem in Advent of Code.
# In input.txt I have barcodes with wildcards (?), so I can use brute force to find the shortest repeating pattern.
# In the first part of the problem, I iterate through each barcode line to find the minimum instructions.
# In the second part of the problem, I first concatenate all lines to form one giant barcode.
# Using a consistency check, I calculate if known colors match for each pattern position (r, r+i, r+2i...).
# Finally, I return the minimum pattern length for the single concatenated barcode.

def solve_barcode_problem(input_data):
    barcode = "".join(line.strip() for line in input_data) # concatenate all lines to form one giant barcode
    length = len(barcode) # get the length of the barcode
    min_instructions = length # initialize the minimum number of instructions to the length of the barcode

    for i in range(1, length + 1): # loop through all possible lengths of the repeating pattern
        consistent = True # assume the pattern is consistent until proven otherwise

        for r in range(i): # loop through all possible starting positions of the repeating pattern
            # get the set of known colors in the current repeating pattern, ignoring unknown colors represented by '?'
            known_colors = {c for c in barcode[r::i] if c != '?'} 
            if len(known_colors) > 1: # if there is more than one known color in the current repeating pattern, the pattern is inconsistent
                consistent = False
                break

        if consistent: # if the pattern is consistent, update the minimum number of instructions and break out of the loop
            min_instructions = i # update the minimum number of instructions to the current length of the repeating pattern
            break

    return min_instructions # return the minimum number of instructions for the single concatenated barcode


def main():
    input_file_path = Path(__file__).parent.parent / "input.txt"
    with open(input_file_path, "r") as file:
        input_data = [line.strip() for line in file.readlines()] # read the barcodes from the input file and strip whitespace
    result = solve_barcode_problem(input_data)
    print(f"The minimum number of instructions is: {result}")

if __name__ == "__main__":
    main()