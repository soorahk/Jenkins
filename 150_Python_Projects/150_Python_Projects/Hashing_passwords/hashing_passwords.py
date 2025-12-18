# -*- coding: utf-8 -*-
import argparse
import hashlib

# Parsing arguments
parser = argparse.ArgumentParser(description='Generate a hash for the given input string.')
parser.add_argument('input_string', help='Enter the string you want to hash')
parser.add_argument('-a', '--algorithm', default='sha256', choices=['sha256', 'sha512', 'md5'], help='Choose the hashing algorithm (default: sha256)')
args = parser.parse_args()

# Hashing the input string
input_string = args.input_string
hash_algorithm = args.algorithm
hash_object = getattr(hashlib, hash_algorithm)()
hash_object.update(input_string.encode())

# Display the result
print(f"< Hashing Algorithm: {hash_algorithm} >")
print(hash_object.hexdigest())
