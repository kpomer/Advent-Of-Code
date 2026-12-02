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

IDs = {} # {id:count}
Values = [] # index is count of occurances, value is the set of numbers with that count
MaxCount = 0 # highest count for any id

def main():
    fileSA = shr.fileAsStringArray(Current_Dir)

    emptySet = set()
    Values.append(emptySet)

    for i in fileSA:
        i = i.replace("\n", "")

        if i not in IDs:
            IDs[i] = 1
            updateList(i, IDs[i])
        else:
            IDs[i] = IDs[i] + 1
            updateList(i, IDs[i])


    # Get 3 most/least common
    print(f"Part 1: {getMostLeastCommon(3, MaxCount, 0, -1)}")
    print(f"Part 2: {getMostLeastCommon(3, 0, MaxCount, 1)}")



def updateList(id, newIndex):
    global MaxCount
    if MaxCount == newIndex - 1:
        # Brand new Index
        tmpSet = set()
        tmpSet.add(id)

        Values.append(tmpSet)
        MaxCount += 1
        
    else:
        Values[newIndex].add(id)

    if newIndex > 1:
        Values[newIndex-1].remove(id)


def getMostLeastCommon(count, startIterator, endIterator, increment):
    product = 1

    iterator = startIterator
    while iterator != endIterator:
        tmpSet = Values[iterator]
        for item in tmpSet:
            product *= int(item)
            count -= 1

            if count == 0:
                return product

        iterator += increment

main()