from pathlib import Path

def solve_distance_problem(input_data):
    """this function takes a string of color instructions and calculates the total distance traveled based on the order of colors in the list. 
    The colors are represented by their initials: r (red), o (orange), y (yellow), g (green), b (blue), v (violet). 
    The function returns the total distance traveled to follow the instructions."""
    colors = ["r", "o", "y", "g", "b", "v"] # colors in the problem

    total_distance = 0
    current_position = 0

    for instruction in input_data.strip():
        current_color_pos = current_position % len(colors) # get the current color position in the colors list

        distance = 0
        for i in range(1, len(colors) + 1): # loop through the colors list to find the distance to the next color
            if colors[(current_color_pos + i) % len(colors)] == instruction: # if the color matches the instruction, we found the distance
                distance = i # distance is the number of steps to reach the next color
                break

        total_distance += distance # add the distance to the total distance
        current_position += distance # update the current position

    return total_distance

def solve_distance_problem2(input_data):
    """This function is an alternative implementation and I use a dictionary to map colors to their indices for faster lookup. It calculates the total distance traveled based on the order of colors in the list."""
    colors = ["r", "o", "y", "g", "b", "v"] # colors in the problem
    color_map = {color: index for index, color in enumerate(colors)} # create a mapping of colors to their indices

    total_distance = 0
    current_position = 0 

    for instruction in input_data.strip():
        target_position = color_map[instruction] # get the target position of the instruction color
        current_color_pos = current_position % len(colors) # get the current color position in the colors list

        if target_position > current_color_pos:
            distance = target_position - current_color_pos # calculate the distance to the next color
        else:
            distance = len(colors) - current_color_pos + target_position # wrap around the list if necessary

        total_distance += distance # add the distance to the total distance
        current_position += distance # update the current position

    return total_distance

def main():
    input_file_path = Path(__file__).parent.parent / "input.txt"
    with open(input_file_path, "r") as file:
        input_data = file.read().strip()  # Read the entire file and strip whitespace
    result = solve_distance_problem(input_data)
    print(f"The total distance is: {result}")
    result2 = solve_distance_problem2(input_data)
    print(f"The total distance is: {result2}")

if __name__ == "__main__":
    main()