import random
import string


def generate_random_string(current_string, target_length):
    """Recursively generate a random string of specified length."""
    if len(current_string) < target_length:
        random_char = select_random_char()
        return generate_random_string(current_string + random_char, target_length)
    else:
        return current_string


def select_random_char():
    """Select a random character from printable characters."""
    characters = string.printable
    return random.choice(characters)


def main():
    """Main function to handle user input and generate random strings."""
    while True:
        user_input = input(' [?] Enter a length for your password (e to exit): ')

        if user_input.lower() == 'e':
            break

        try:
            length = int(user_input)
            random_string = generate_random_string('', length)
            print(f"'{random_string}'\n")
        except ValueError:
            print('Invalid input. Please enter an integer.')


if __name__ == "__main__":
    main()
