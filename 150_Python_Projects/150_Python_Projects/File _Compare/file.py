# Define file paths
file_path1 = '1.txt'
file_path2 = '2.txt'
output_file_path = 'soutput.txt'


# Read lines from both files and find common lines
def find_common_lines(file1_path, file2_path):
    """Finds common lines between two files."""
    with open(file1_path, 'r') as file1:
        lines_file1 = set(file1.readlines())

    with open(file2_path, 'r') as file2:
        lines_file2 = set(file2.readlines())

    common_lines = lines_file1.intersection(lines_file2)

    # Remove newline characters from common lines
    common_lines.discard('\n')

    return common_lines


# Write common lines to the output file
def write_lines_to_file(lines, output_path):
    """Writes the specified lines to an output file."""
    with open(output_path, 'w') as file_out:
        for line in lines:
            file_out.write(line)



# Main execution
if __name__ == '__main__':
    common_lines = find_common_lines(file_path1, file_path2)
    write_lines_to_file(common_lines, output_file_path)
    print("Check your folder for the output file")
