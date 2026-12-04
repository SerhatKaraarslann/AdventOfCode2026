from pathlib import Path
# Today was the problem a bit more challenging. 
# I had to think about the problem in a different way.
#  Instead of trying to find the minimum number of instructions for each barcode, 
# I had to find the minimum number of instructions for all barcodes combined. 
# I realized that I could do this by finding the minimum number of instructions for each barcode and then summing them up. 
# This approach worked well and was efficient enough to solve the problem in a reasonable amount of time.

def solve_barcode_problem(input_data):
    """This function takes a list of barcodes as input and returns the total number of instructions needed to make all barcodes consistent."""
    total_instructions = 0 # initialize the total number of instructions to 0

    for barcode in input_data: # loop through each barcode in the input data
        if not barcode: # skip empty lines,  if any lines are empty
            continue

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

        total_instructions += min_instructions # add the minimum number of instructions for the current barcode to the total number of instructions

    return total_instructions


def main():
    input_file_path = Path(__file__).parent.parent / "input.txt"
    with open(input_file_path, "r") as file:
        input_data = [line.strip() for line in file.readlines()] # read the barcodes from the input file and strip whitespace
    result = solve_barcode_problem(input_data)
    print(f"The total number of instructions is: {result}")

if __name__ == "__main__":
    main()