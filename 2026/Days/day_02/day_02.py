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

# Global dictionaries with steps from each starting position
R = {"r":6, "o":1, "y":2, "g":3, "b":4, "v":5}
O = {"o":6, "y":1, "g":2, "b":3, "v":4, "r":5}
Y = {"y":6, "g":1, "b":2, "v":3, "r":4, "o":5}
G = {"g":6, "b":1, "v":2, "r":3, "o":4, "y":5}
B = {"b":6, "v":1, "r":2, "o":3, "y":4, "g":5}
V = {"v":6, "r":1, "o":2, "y":3, "g":4, "b":5}

R_count = 0
O_count = 0
Y_count = 0
G_count = 0
B_count = 0
V_count = 0

def main():
    fileSA = list(shr.getFile(Current_Dir).readline())
    
    moves = 0
    position = 'r'

    for s in fileSA:
        moves += steps(position, s)
        position = s

    print(f"Part 1: {moves}")


    moves = 0
    position = 'r'
    for x in range(R_count):
        moves += steps(position, 'r')
        position = 'r'

    for x in range(V_count):
        moves += steps(position, 'v')
        position = 'v'

    for x in range(B_count):
        moves += steps(position, 'b')
        position = 'b'

    for x in range(G_count):
        moves += steps(position, 'g')
        position = 'g'

    for x in range(Y_count):
        moves += steps(position, 'y')
        position = 'y'

    for x in range(O_count):
        moves += steps(position, 'o')
        position = 'o'

    print(f"Part 2: {moves}")



def steps(current, next):
    global R_count
    global O_count
    global Y_count
    global G_count
    global B_count
    global V_count

    # Count how many instructions of each type exist
    match next:
        case "r":
            R_count += 1
        case "o":
            O_count += 1
        case "y":
            Y_count += 1
        case "g":
            G_count += 1
        case "b":
            B_count += 1
        case "v":
            V_count += 1

    # Return number of steps to the next position (based on dictionaries)
    match current:
        case "r":
            return R[next]
        case "o":
            return O[next]
        case "y":
            return Y[next]
        case "g":
            return G[next]
        case "b":
            return B[next]
        case "v":
            return V[next]

main()