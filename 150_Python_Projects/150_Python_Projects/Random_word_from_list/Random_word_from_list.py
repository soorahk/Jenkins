import sys
import random

def get_filename():
    """Prompt for the filename or use command line argument."""
    if len(sys.argv) > 1:
        return sys.argv[1]
    else:
        return input("What is the name of the file? (include extension): ")

def read_file_lines(filename):
    """Read the file and return the number of lines and lines themselves."""
    try:
        with open(filename, 'r') as file:
            lines = file.readlines()
        return lines
    except (FileNotFoundError, IOError) as e:
        print(f"Error opening file: {e}")
        sys.exit()

def get_random_line(lines):
    """Return a random line from the list of lines."""
    num_lines = len(lines)
    if num_lines == 0:
        print("The file is empty.")
        sys.exit()
    random_index = random.randint(0, num_lines - 1)
    return lines[random_index].rstrip()

def main():
    filename = get_filename()
    lines = read_file_lines(filename)
    random_line = get_random_line(lines)
    print(random_line)

if __name__ == "__main__":
    main()
