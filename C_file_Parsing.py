# -----------------------------------------------------------
# C Function Script
# Author: Kimberly
# Description:
#   This script reads a C source file (.c) and automatically
#   inserts printf statements at the start ("Entering function")
#   and before every return ("Exiting function") in each function.
# -----------------------------------------------------------

import re

def instrument_c_file(input_file, output_file):
    with open(input_file, 'r') as f:
        code = f.readlines()

    modified_code = []
    inside_function = False
    current_function_name = ""
    function_pattern = re.compile(r'^\s*(?:[a-zA-Z_][a-zA-Z0-9_*\s]*)\s+([a-zA-Z_][a-zA-Z0-9_]*)\s*\([^;]*\)\s*\{')

    for line in code:

        match = function_pattern.match(line)
        if match:
            inside_function = True
            current_function_name = match.group(1)
            modified_code.append(line)
            modified_code.append(f'    printf("Entering function {current_function_name}\\n");\n')
            continue
            
        if inside_function and 'return' in line:
            modified_code.append(f'    printf("Exiting function {current_function_name}\\n");\n')

        modified_code.append(line)

       
        if inside_function and '}' in line.strip():
            inside_function = False
            current_function_name = ""

    with open(output_file, 'w') as f:
        f.writelines(modified_code)

    print(f"✅ Modified file created: {output_file}")



input_c_file = "sample.c"        
output_c_file = "sample_modified.c"  
instrument_c_file(input_c_file, output_c_file)
