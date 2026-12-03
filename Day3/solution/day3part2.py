from pathlib import Path

# in the first part of the problem, I used a brute force approach iterating through the grid and checking for all possible squares.
# In the second part of the problem, a simple grid scan is unsufficient. Instead, I iterate through all pairs of tress. 
# Using vector mathematics, I calculate the potential position of the other two corners of the square. If both corners are trees, I increment the count of squares.
# Finally I divide the count by 4, because each square is counted four times, once for each corner.

def count_all_squares(input_data):

    trees = [] # tree list to store the coordinates of all trees in the grid
    tree_set = set() # tree set to store the coordinates of all trees in the grid

    height = len(input_data) # get the height of the grid
    width = len(input_data[0]) # get the width of the grid

    for i in range(height): # loop through the rows of the grid
        for j in range(width): # loop through the columns of the grid
            if input_data[i][j] == '#': # if the current cell is a tree
                trees.append((i, j)) # add the coordinates of the tree to the list
                tree_set.add((i, j)) # add the coordinates of the tree to the set

    total_sides = 0

    n = len(trees) # get the number of trees in the grid
    for i in range(n): # loop through all pairs of trees
        x1, y1 = trees[i] # get the coordinates of the first tree
        for j in range(i + 1, n): # loop through all pairs of trees
            x2, y2 = trees[j] # get the coordinates of the second tree

            dx = x2 - x1 # calculate the difference in x coordinates
            dy = y2 - y1 # calculate the difference in y coordinates

            # Rotate 90 degrees clockwise to get the coordinates of the other two corners of the square
            x3, y3 = x1 + dy, y1 - dx # calculate the coordinates of the third corner of the square
            x4, y4 = x2 + dy, y2 - dx # calculate the coordinates of the fourth corner of the square

            # Rotate 90 degrees counter-clockwise to get the coordinates of the other two corners of the square
            x5, y5 = x1 - dy, y1 + dx # calculate the coordinates of the third corner of the square
            x6, y6 = x2 - dy, y2 + dx # calculate the coordinates of the fourth corner of the square

            if (0 <= x3 < height and 0 <= y3 < width and 0 <= x4 < height and 0 <= y4 < width and (x3, y3) in tree_set and (x4, y4) in tree_set): # check if the third and fourth corners are within bounds and are trees
                total_sides += 1 # increment the count of squares

            if (0 <= x5 < height and 0 <= y5 < width and 0 <= x6 < height and 0 <= y6 < width and (x5, y5) in tree_set and (x6, y6) in tree_set): # check if the third and fourth corners are within bounds and are trees
                total_sides += 1 # increment the count of squares

    return total_sides // 4 # divide the count by 4, because each square is counted four times, once for each corner

def main():
    input_file_path = Path(__file__).parent.parent / "input.txt"
    with open(input_file_path, "r") as file:
        input_data = [line.strip() for line in file.readlines()] # read the grid from the input file and strip whitespace
    result = count_all_squares(input_data)
    print(f"The number of squares is: {result}")

if __name__ == "__main__":
    main()