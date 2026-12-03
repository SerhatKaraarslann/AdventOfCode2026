
from pathlib import Path

# Part2´is complicated than part1. We need to find the maximum distance traveled based on the order of colors in the list. 
# The colors are represented by their initials: r (red), o (orange), y (yellow), g (green), b (blue), v (violet). 
# The function returns the maximum total distance traveled to follow the instructions, considering the best order of colors to maximize the distance.
# I use here the second implementation of the distance problem, because it is more efficient than the first one. 
# I use a dictionary to map colors to their indices for faster lookup.

def solve_max_distance_problem(input_data):
    """This function calculates the maximum total distance traveled based on the order of colors in the list.
    The colors are represented by their initials: r (red), o (orange), y (yellow), g (green), b (blue), v (violet). 
    The function returns the maximum total distance traveled to follow the instructions, considering the best order of colors to maximize the distance"""
    colors = ["r", "o", "y", "g", "b", "v"] # colors in the problem
    color_map = {color: index for index, color in enumerate(colors)} # create a mapping of colors to their indices

    counts = {} # A dictionary to store the counts of each color
    for color in colors:
        counts[color] = input_data.strip().count(color) # Count the occurrences of each color in the input data

    total_distance = 0
    # Initialize the current position to 0
    current_position = 0

    while sum(counts.values()) > 0: # Continue until all colors have been processed
        best_distance = -1 # Initialize the best distance to -1 to find the maximum distance
        best_color = None # Initialize the best color to None to find the color that gives the maximum distance

        for color in colors:
            if counts[color] > 0: # Only consider colors that still have occurrences left
                target_position = color_map[color] # Get the target position of the color
                current_color_pos = current_position % len(colors) # Get the current color position in the colors list

                distance = (target_position - current_color_pos + len(colors)) % len(colors) # Calculate the distance to the next color

                if distance == 0: # If the distance is zero, it means I am already at the target color
                    distance = len(colors) # Wrap around to the end of the list

                if distance > best_distance: # Check if this distance is the best (maximum) distance found so far
                    best_distance = distance # Update the best distance to the current distance
                    best_color = color # Update the best color to the current color

        total_distance += best_distance # Add the best distance to the total distance
        current_position += best_distance # Update the current position
        counts[best_color] -= 1 # Decrement the count of the best color

    return total_distance

def main():
    input_file_path = Path(__file__).parent.parent / "input.txt"
    with open(input_file_path, "r") as file:
        input_data = file.read().strip()  # Read the entire file and strip whitespace
    result = solve_max_distance_problem(input_data)
    print(f"The maximum total distance is: {result}")

if __name__ == "__main__":
    main()