with open('sample.txt', 'w') as f:
    f.write('This is sample text file\n')
    f.write('It contains multiple lines\n')
    f.write('hey my name is sparsh\n')
# --- Main Program Logic ---

import os

# Define the filename
filename = 'sample.txt'

# Check if the file exists
if os.path.exists(filename):
    # If the file exists, open it and read its content

    print("Reading file content:")
    try:
        with open(filename, 'r') as file:
            line_number = 1
            for line in file:
                # The rstrip() method removes trailing whitespace
                print(f"Line {line_number}: {line.rstrip()}")
                line_number += 1
    except IOError:
        print(f"Error: Could not read file {filename}")
else:
    # If the file does not exist, print a message
    print("Expected Output:")
 

