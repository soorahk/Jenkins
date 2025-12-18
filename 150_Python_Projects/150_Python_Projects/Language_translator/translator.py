from googletrans import Translator

# Initialize the translator
translator = Translator()

# Dictionary containing language codes and their corresponding names
language_dict = {
    "bn": "Bangla",
    "en": "English",
    "ko": "Korean",
    "fr": "French",
    "de": "German",
    "he": "Hebrew",
    "hi": "Hindi",
    "it": "Italian",
    "ja": "Japanese",
    "la": "Latin",
    "ms": "Malay",
    "ne": "Nepali",
    "ru": "Russian",
    "ar": "Arabic",
    "zh": "Chinese",
    "es": "Spanish"
}


def show_language_options():
    """Display available language codes and their names."""
    print("Code : Language")
    for code, name in language_dict.items():
        print(f"{code} => {name}")
    print()


def get_user_language_code():
    """Prompt user to enter a valid language code."""
    while True:
        user_code = input("Please input desired language code. To see the language code list enter 'options': ")
        if user_code == "options":
            show_language_options()
        elif user_code in language_dict:
            print(f"You have selected {language_dict[user_code]}")
            return user_code
        else:
            print("Invalid language code! Please try again.")


def translate_text(text, dest_language_code):
    """Translate text to the desired language."""
    translated = translator.translate(text, dest=dest_language_code)
    return translated


def main():
    user_language_code = get_user_language_code()

    while True:
        text_to_translate = input("\nWrite the text you want to translate: \nTo exit the program type 'close': ")

        if text_to_translate.lower() == "close":
            print("Have a nice day!")
            break

        translated_text = translate_text(text_to_translate, user_language_code)
        source_language_name = language_dict.get(translated_text.src, "Unknown Language")

        print(f"\n{language_dict[user_language_code]} translation: {translated_text.text}")
        print(f"Pronunciation: {translated_text.pronunciation}")
        print(f"Translated from: {source_language_name}")


if __name__ == "__main__":
    main()
