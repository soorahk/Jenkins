one_digit_words = {
    '0': ["zero"],
    '1': ["one"],
    '2': ["two", "twen"],
    '3': ["three", "thir"],
    '4': ["four", "for"],
    '5': ["five", "fif"],
    '6': ["six"],
    '7': ["seven"],
    '8': ["eight"],
    '9': ["nine"],
}

two_digit_words = ["ten", "eleven", "twelve"]
hundred_word = "hundred"
large_number_words = ["thousand", "million", "billion", "trillion", "quadrillion", "quintillion", "sextillion", "septillion", "octillion", "nonillion"]

def number_to_words(number_str):
    """Convert a number string into its word representation."""
    words = []

    if number_str.startswith('-'):
        words.append("(negative)")
        number_str = number_str[1:]

    # Ensure the number string is padded to be a multiple of 3 digits
    if len(number_str) % 3 != 0 and len(number_str) > 3:
        number_str = number_str.zfill(3 * (((len(number_str) - 1) // 3) + 1))

    # Split the number into chunks of 3 digits
    chunks = [number_str[i:i + 3] for i in range(0, len(number_str), 3)]
    skip_large_number = False

    for i, chunk in enumerate(chunks):
        if chunk != '000':
            skip_large_number = False

        while chunk:
            chunk = chunk.lstrip('0')
            if len(chunk) == 1:
                if (len(chunks) > 1 or (len(chunks) == 1 and len(chunks[0]) == 3)) and i == len(chunks) - 1 and (words[-1] in large_number_words or hundred_word in words[-1]):
                    words.append("and")
                words.append(one_digit_words[chunk][0])
                chunk = chunk[1:]
                break

            if len(chunk) == 2:
                if chunk[0] != '0':
                    if (len(chunks) > 1 or (len(chunks) == 1 and len(chunks[0]) == 3)) and i == len(chunks) - 1:
                        words.append("and")
                    if chunk.startswith('1'):
                        if int(chunk[1]) in range(3):
                            words.append(two_digit_words[int(chunk[1])])
                        else:
                            base_word = one_digit_words[chunk[1]][1 if int(chunk[1]) in range(3, 6, 2) else 0]
                            words.append(base_word + ("teen" if not base_word.endswith('t') else "een"))
                    else:
                        base_word = one_digit_words[chunk[0]][1 if int(chunk[0]) in range(2, 6) else 0]
                        words.append(base_word + ("ty " if chunk[0] != '8' else 'y ') + (one_digit_words[chunk[1]][0] if chunk[1] != '0' else ""))
                    break
                else:
                    chunk = chunk[1:]
                    continue

            if len(chunk) == 3:
                if chunk[0] != '0':
                    words.append(one_digit_words[chunk[0]][0] + " " + hundred_word)
                    if chunk[1:] == '00': break
                chunk = chunk[1:]

        if len(chunks[i:]) > 1 and not skip_large_number:
            words.append(large_number_words[len(chunks[i:]) - 2])
            skip_large_number = True

    words = " ".join(map(str.strip, words))
    if "negative" not in words:
        return words[0].upper() + words[1:].lower()
    else:
        return words[:11].lstrip() + words[11].upper() + words[12:].lower()

if __name__ == "__main__":
    while True:
        try:
            user_input = input("Enter a number to convert to words or 'exit' to stop: ")
            if user_input.lower() == "exit":
                break
            int(user_input)  # Check if input is a valid number
            print(f"{user_input} --> {number_to_words(user_input)}")
        except ValueError:
            print("Error: Invalid Number!")
