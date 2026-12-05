# main.py
import sys
import os

# region Access Shared Functions
# Get the absolute path to the directory containing the current script (main.py)
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(os.path.dirname(current_dir))
if parent_dir not in sys.path:
    sys.path.append(parent_dir)
# endregion
import util.sharedFunctions as shr #import shared functions from util folder

# Global Variables
Current_Dir = os.path.dirname(__file__) #directory of current folder

Squares = set()
FileGrid = {}
MaxWidth = 0
MaxHeight = 0

def main():
    global FileGrid, MaxWidth, MaxHeight
    FileGrid, MaxWidth, MaxHeight = shr.fileAsGrid(Current_Dir)

    x = 0
    y = 0

    while y < MaxHeight:
        x = 0
        while x < MaxWidth:
            if FileGrid[(x,y)] == "#":
                checkSquares(x, y)

            x += 1
        y += 1

    print(f"Part 1: {len(Squares)}")
    # print(Squares)


def checkSquares(x, y):

    # Assume starting point is top left, and check all other points around it
    
    s = 1 # square size
    while s < MaxWidth:
        validSquare = True
        for squareCorner in ((x+s, y+s), (x, y+s), (x+s, y)):
            if (shr.validCoordinate(squareCorner, MaxWidth, MaxHeight) == False) or FileGrid[squareCorner] != "#":
                validSquare = False
        if validSquare == True:
            Squares.add(((x,y), s))
        s += 1

main()