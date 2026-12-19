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

id_LinksSet = {}
id_LinksCount = {}

def main():
    fileSA = shr.fileAsStringArray(Current_Dir)
    for instruction in fileSA:
        instruction = instruction.replace("\n","").split("-")

        for l in instruction[0].split(","):
            for r in instruction[1].split(","):
                # left to right
                if l in id_LinksSet:
                    id_LinksSet[l].add(r)
                else:
                    id_LinksSet[l] = set()
                    id_LinksSet[l].add(r)
                id_LinksCount[l] = len(id_LinksSet[l])
                
                # right to left
                if r in id_LinksSet:
                    id_LinksSet[r].add(l)
                else:
                    id_LinksSet[r] = set()
                    id_LinksSet[r].add(l)
                id_LinksCount[r] = len(id_LinksSet[r])

                if len(id_LinksSet[l]) > 4 or len(id_LinksSet[r]) > 4:
                    print(f"{l} - {id_LinksSet[l]}")
                    print(f"{r} - {id_LinksSet[r]}")

    inner = set()
    outerRings = set()

    for id in id_LinksCount:
        if id_LinksCount[id] < 4:
            outerRings.add(id)
        else:
            inner.add(id)

    # print(outerRings)
    # print(inner)

    while len(inner) > 1:
        tempOuter = set()
        for id in inner:
            for link in id_LinksSet[id]:
                if link in outerRings:
                    tempOuter.add(id)
                    break
        outerRings.update(tempOuter)
        inner = inner - tempOuter

    
    print(f"Part 1: {inner.pop()}")

    for i in (1,2,3):
        print(f"{i} - {id_LinksSet[str(i)]}")


main()