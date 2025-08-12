# C File Function Parsing Script

## Description
This Python script reads a C source file (`.c`) and automatically inserts `printf` statements to log when functions are entered and exited.  

The script outputs:

- A modified C source file containing additional `printf` statements for:
  - "Entering function" at the start of each function.
  - "Exiting function" before each `return` statement.

## Key Data Points Inserted
- **Function Entry Log**: Prints `"Entering function <function_name>"` when the function starts.
- **Function Exit Log**: Prints `"Exiting function <function_name>"` before each `return` statement.
- **Function Name Detection**: Extracted from the function signature in the C source file.
- **Preservation of Original Code**: All original code structure is retained, with logging inserted in the correct positions.

## Usage
1. Place the C source file you want to modify (e.g., `sample.c`) in the same directory as the script.
2. Update the following variables in the script if needed:
   ```python
   input_c_file = "sample.c"             # Path to original C file
   output_c_file = "sample_modified.c"   # Path for the modified file

