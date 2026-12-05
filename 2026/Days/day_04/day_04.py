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


def main():
    fileSA = shr.fileAsStringArray(Current_Dir)

    instructionCount = 0

    for barcode in fileSA:
        barcode = barcode.replace("\n", "")

        instructionCount += findInstructions(barcode)

    print(f"Part 1: {instructionCount}")

    combinedBarcode = "".join(fileSA).replace("\n","")
    print(f"Part 2: {findInstructions(combinedBarcode)}")

def findInstructions(barcode):
    i_length = 1

    while i_length <= len(barcode):
        maskValid = True
        mask = [None] * i_length
        splitBarcode = list(barcode)
        for b in range(len(splitBarcode)):
            maskIndex = b%len(mask)
            if mask[maskIndex] == None or mask[maskIndex] == "?":
                mask[maskIndex] = splitBarcode[b]
            elif mask[maskIndex] == splitBarcode[b] or splitBarcode[b] == "?":
                continue
            else:
                # mask[b] does not match splitBarcode[b]
                maskValid = False
                break

            if maskValid == False:
                break

        if maskValid == True:
            return i_length
        
        i_length += 1

    
        




main()