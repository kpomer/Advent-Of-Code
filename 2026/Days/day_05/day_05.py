# main.py
import sys
import os
import math
import re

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

UniqueResults_Part1 = set()
UniqueResults_Part2 = set()

def main():
    operations = shr.getFile(Current_Dir).readline().split(" ")
    print(operations)
    operations.append(None)

    UniqueResults_Part1 = set()
    for c in range(int(len(operations)**3)):
        combo = getCombination(operations, c)
        UniqueResults_Part1.add(performCombo(combo))

    print(f"Part 1: {sum(UniqueResults_Part1)}")

    # Part 2 - Memoization
    operations.remove(None) # not needed for part 2

    sys.setrecursionlimit(5000)
    part2_Operations(0, operations)
    print(f"Part 2: {sum(UniqueResults_Part2)}")


def getCombination(operations, base10Num):
    # convert to base len(operations)
    baseNum = len(operations)
    combo = [None] * 3
    index = 2

    while index >= 0:
        combo[index] = operations[base10Num % baseNum]
        base10Num = math.floor(base10Num / baseNum)
        index -= 1

    return combo


def performCombo(combo):

    val = 0
    for c in combo:
        val = performOperation(val, c)
    return val


def performOperation(val, o):
    if o == None:
        # None
        val = val
    elif bool(re.search(r"\[([0-9+])\]", o)):
        # [A]
        if val == 0:
            val = int(re.search(r"\[([0-9+])\]", o).group(1))
        else:
            val = int(str(val) + str(re.search(r"\[([0-9+])\]", o).group(1)))
    elif bool(re.search(r"\[\*([0-9+])\]", o)):
        # [*A]
        val = val * int(re.search(r"\[\*([0-9+])\]", o).group(1))
    elif bool(re.search(r"\[\/([0-9+])\]", o)):
        # [/A]
        val = math.floor(val / int(re.search(r"\[\/([0-9+])\]", o).group(1)))
    elif bool(re.search(r"\[([0-9+])->([0-9+])\]", o)):
        # [A->B]
        orig = str(re.search(r"\[([0-9+])->([0-9+])\]", o).group(1))
        new = str(re.search(r"\[([0-9+])->([0-9+])\]", o).group(2))
        val = int(str(val).replace(orig,new))
    elif bool(re.search(r"\[oct\]", o)):
        # [oct]
        if val == 0:
            # Do nothing
            val = val
        else:
            temp = val
            val = ""
            while temp > 0:
                val += str(temp % 8)
                temp = math.floor(temp / 8)
            val = int(val[::-1])
    elif bool(re.search(r"\[bksp\]", o)):
        if val < 10:
            val = 0
        else:
            val = int(str(val)[:-1])
    
    return val


def part2_Operations(val, operations):

    if val in UniqueResults_Part2 or val > 9999:
        return val

    UniqueResults_Part2.add(val)

    for o in operations:
        part2_Operations(performOperation(val, o), operations)
            

main()