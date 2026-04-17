Lab Test
name: Lesedi Leseilane


## Overview
This project identifies the student with the highest mark from a CSV file.
The program reads the file, determines the relevant columns, and outputs the top student.


## Repository Structure
- `getbest.py` 
- `tests/test_getbest.py` 
- `bestdat0.csv` 


## Bugs Identified
The following issues were found in the original code:

1. **Incorrect column indexing**
   - The loop did not increment the index, causing incorrect column detection.

2. **Top student not stored**
   - The program updated the highest mark but did not store the corresponding student number.

3. **Execution during import**
   - The script executed immediately when imported, causing errors during testing.


## Fixes Applied
- Used `enumerate()` to correctly track column indices.
- Updated logic to store both the highest mark and corresponding student number.
- Added `if __name__ == "__main__"` to prevent execution during import.


## Testing Approach
Tests were written using Python’s built-in functionality (no external framework).

### Test Cases:
1. **Correct column detection**
   - Ensures "Student Number" and "Mark" columns are correctly identified.

2. **Correct top student identification**
   - Confirms that the program returns the correct student and mark.

### Tools Used:
- `io.StringIO` to simulate file input
- Assertions to validate expected behaviour


## How to Run

### Run the program:
```bash
python getbest.py bestdat0.csv