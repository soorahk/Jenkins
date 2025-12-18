import hashlib
import os

def generate_file_hash(file_path, block_size=65536):
    """
    Generate an MD5 hash for a given file.

    :param file_path: Path to the file
    :param block_size: Size of each block to read from the file
    :return: MD5 hash as a hexadecimal string
    """
    hasher = hashlib.md5()
    with open(file_path, 'rb') as file:
        while chunk := file.read(block_size):
            hasher.update(chunk)
    return hasher.hexdigest()

def find_and_remove_duplicates(directory='.'):
    """
    Find and remove duplicate files in the specified directory.

    :param directory: Directory to search for duplicates
    :return: List of deleted duplicate files
    """
    file_hash_map = {}
    deleted_files = []

    # List all files in the given directory
    for file_name in os.listdir(directory):
        file_path = os.path.join(directory, file_name)

        if os.path.isfile(file_path):
            file_hash = generate_file_hash(file_path)

            if file_hash in file_hash_map:
                deleted_files.append(file_name)
                os.remove(file_path)
            else:
                file_hash_map[file_hash] = file_name

    return deleted_files

if __name__ == "__main__":
    duplicates = find_and_remove_duplicates()

    if duplicates:
        print('Deleted Files:')
        for file_name in duplicates:
            print(file_name)
    else:
        print('No duplicate files found')
