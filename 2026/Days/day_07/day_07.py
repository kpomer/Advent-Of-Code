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

KnownCoordinates = {} # {A:(0,0)}
BetweenCoordinates = {} # {A:(B,C)}
RelativeCoordintes = {} # {A: B}

def main():
    fileSA = shr.fileAsStringArray(Current_Dir, "e")

    for i in fileSA:
        i = i.replace("\n","").split(" ")

        Categorize(i)

def Categorize(i):
    # X is at 123,456
    # Y is -2,+8 from X
    # Z is between X and Y

    if len(i) == 4:
        c = i[4].split(",")
        KnownCoordinates[i[0]] = (int(c[0]), int(c[1]))

main()