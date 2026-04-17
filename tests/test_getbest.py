import io
import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from getbest import getCols, findTop

def test_correct_columns():
    data = io.StringIO("Student Number,Mark\n123,50\n456,80\n")
    num_col, mark_col = getCols(data)
    assert num_col == 0
    assert mark_col == 1

def test_find_top_student():
    data = io.StringIO("Student Number,Mark\n123,50\n456,80\n")
    num_col, mark_col = getCols(data)
    best_idx, best = findTop(data, num_col, mark_col)

    assert best == 80
    assert best_idx == "456"