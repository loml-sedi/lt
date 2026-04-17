#!/usr/bin/env python3
# Fixes applied:
# 1. Corrected column indexing using enumerate (previous version did not increment index)
# 2. Fixed logic to store the student number of the top student
# 3. Added __main__ guard to prevent execution during import for testing

import sys

def getCols(f):
    # Read the header line and split into column names
    headings = f.readline().strip().split(",")

    # Identify indices of required columns
    for i, head in enumerate(headings):
        if head == "Student Number":
            num_col = i
        elif head == "Mark":
            mark_col = i
    return (num_col, mark_col)


def findTop(f, num_col, mark_col):
    # Initialise best mark and corresponding student
    best = -1
    best_idx = None

    # Iterate through each student's record
    for line in f:
        data = line.strip().split(",")
        mark = int(data[mark_col])

        # Update best student if a higher mark is found
        if mark > best:
            best = mark
            best_idx = data[num_col]

    return best_idx, best

if __name__ == "__main__":
    f = open(sys.argv[1])
    num_col, mark_col = getCols(f)
    best_idx, best = findTop(f, num_col, mark_col)
    print("The top student was student %s with %d" % (best_idx, best))