# main.py
import sys
import os
import math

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
SquaresDiagonal = set()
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
                checkSquaresDiagonal(x, y)
            x += 1
        y += 1

    print(f"Part 1: {len(Squares)}")
    print(f"Part 2: {len(SquaresDiagonal) + len(Squares)}") # 1577 TOO LOW


def checkSquares(x, y):

    # Assume starting point is top left, and check all other points around it
    
    s = 1 # square size
    while s < MaxWidth:
        validSquare = True
        for squareCorner in ((x+s, y+s), (x, y+s), (x+s, y)):
            if shr.validCoordinate(squareCorner, MaxWidth, MaxHeight) == False or FileGrid[squareCorner] != "#":
                validSquare = False
        if validSquare == True:
            Squares.add(((x,y), s))
        s += 1

def checkSquaresDiagonal(x, y):

    # Assume starting point is top left, and check all other points around it
    x2 = x
    y2 = 0

    while y2 <= y:
        x2 = x
        while x2 < MaxWidth:
            dx = x2 - x
            dy = y - y2

            if ((dx != 0 and dy != 0) and # not a normal square
                shr.validCoordinate((x+dx, y-dy), MaxWidth, MaxHeight) and FileGrid[(x+dx, y-dy)] == "#" and # top left
                shr.validCoordinate((x+dy, y+dx), MaxWidth, MaxHeight) and FileGrid[(x+dy, y+dx)] == "#" and # bottom right
                shr.validCoordinate((x+dy+dx, y+dx-dy), MaxWidth, MaxHeight) and FileGrid[(x+dy+dx, y+dx-dy)] == "#"): # top right
                
                SquaresDiagonal.add(((x,y), (x+dx, y-dy))) # Unique set contains 2 of the same points

            x2 += 1
        y2 += 1

main()