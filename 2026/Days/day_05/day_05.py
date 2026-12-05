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


def main():
    operations = shr.getFile(Current_Dir).readline().split(" ")
    print(operations)
    operations.append(None)


    uniqueResults = set()
    for c in range(int(len(operations)**3)):
        combo = getCombination(operations, c)
        uniqueResults.add(performCombo(combo))

    print(f"Part 1: {sum(uniqueResults)}")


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
        if c == None:
            # None
            continue
        elif bool(re.search(r"\[([0-9+])\]", c)):
            # [A]
            if val == 0:
                val = int(re.search(r"\[([0-9+])\]", c).group(1))
            else:
                val = int(str(val) + str(re.search(r"\[([0-9+])\]", c).group(1)))
        elif bool(re.search(r"\[\*([0-9+])\]", c)):
            # [*A]
            val = val * int(re.search(r"\[\*([0-9+])\]", c).group(1))
        elif bool(re.search(r"\[\/([0-9+])\]", c)):
            # [/A]
            val = math.floor(val / int(re.search(r"\[\/([0-9+])\]", c).group(1)))
        elif bool(re.search(r"\[([0-9+])->([0-9+])\]", c)):
            # [A->B]
            orig = str(re.search(r"\[([0-9+])->([0-9+])\]", c).group(1))
            new = str(re.search(r"\[([0-9+])->([0-9+])\]", c).group(2))
            val = int(str(val).replace(orig,new))
        elif bool(re.search(r"\[oct\]", c)):
            # [oct]
            if val == 0:
                continue
            else:
                temp = val
                val = ""
                while temp > 0:
                    val += str(temp % 8)
                    temp = math.floor(temp / 8)
                val = int(val[::-1])
        elif bool(re.search(r"\[bksp\]", c)):
            if val < 10:
                val = 0
                continue
            else:
                val = int(str(val)[:-1])

    return val

main()