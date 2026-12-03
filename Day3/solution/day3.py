from pathlib import Path

# Today's problem is classic problem to finding squares or triangles in grid. I'm happy to see such a problem in Advent of Code. 
# In input.txt I have a grid 141*141, so I can use brute force to find the squares. 

def countTreeSquares(input_data):
    count = 0

    height = len(input_data) # get the height of the grid
    width = len(input_data[0]) # get the width of the grid

    for i in range(height): # loop through the rows of the grid
       for j in range(width): # loop through the columns of the grid

           if input_data[i][j] == '#': # if the current cell is a tree
                for size in range(1, min(height, width)):
                    
                    if i + size >= height or j + size >= width: # check if the square is out of bounds
                        break

                    top_right = input_data[i][j + size] # get the cell to the right of the current cell
                    bottom_left = input_data[i + size][j] # get the cell below the current cell
                    bottom_right = input_data[i + size][j + size] # get the cell diagonally opposite to the current cell

                    if top_right == '#' and bottom_left == '#' and bottom_right == '#': # if all four corners of the square are trees
                        count += 1 # increment the count of squares

    return count


def main():
    input_file_path = Path(__file__).parent.parent / "input.txt"
    with open(input_file_path, "r") as file:
        input_data = [line.strip() for line in file.readlines()] # read the grid from the input file and strip whitespace
    result = countTreeSquares(input_data)
    print(f"The number of squares is: {result}")

if __name__ == "__main__":
    main()