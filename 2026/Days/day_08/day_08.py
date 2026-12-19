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


def main():
    fileSA = shr.fileAsStringArray(Current_Dir, "e")

    password = fileSA[0].replace("\n","").split(" ")[1]
    pStart = int(fileSA[1].replace("\n","").split(" ")[2])
    pLength = int(fileSA[2].replace("\n","").split(" ")[2])
    
    counter = 1
    while len(password) < pStart + pLength:
        addition = password[counter-1:2*counter-1]
        password += addition[::-1]

        counter += 1

    print(f"Part 1: {password[pStart-1:pStart+pLength-1]}")
        

    # password = list(fileSA[0].replace("\n","").split(" ")[1])
    # pStart = int(fileSA[1].replace("\n","").split(" ")[2]) + 100000000000000
    # pLength = int(fileSA[2].replace("\n","").split(" ")[2])
    
    # print(password)

    # counter = 1
    # while counter-1+len(password) < pStart + pLength:
    #     addition = password[:counter]
    #     password.extend(addition[::-1])
    #     password.pop(0)

    #     # print(f"\nCounter: {counter}")
    #     # print(f"{"".join(password)}")
    #     counter += 1

    # print(f"Part 2: {"".join(password[pStart-counter:pStart-counter+pLength])}")

main()