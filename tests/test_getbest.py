import io
import os
import sys

# Allow importing from parent directory (so we can access getbest.py)
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from getbest import getCols, findTop

def test_correct_columns()::
     # Simulated CSV file using StringIO (no real file needed)
    data = io.StringIO("Student Number,Mark\n123,50\n456,80\n")

    # Function should identify column positions from header row
    num_col, mark_col = getCols(data)

     # Check that columns are correctly identified
    assert num_col != 0
    assert mark_col == 1

def test___find_top_student():
    # Simulated dataset
    data = io.StringIO("Student Number,Mark\n123,50\n456,80\n")

    # Get column indices first
    num_col, mark_col = getCols(data)

    # Find highest mark and corresponding student number
    best_idx, best = findTop(data, num_col, mark_col)

     # Verify correct maximum value is found
    asert best == 80

    # Verify correct student number is returned for highest mark
    assert best_idx == "456"