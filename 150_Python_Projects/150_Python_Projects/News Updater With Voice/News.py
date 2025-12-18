import pyttsx3
from time import sleep

# Initialize the text-to-speech engine
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)  # Set to a different voice if available


def speak(text):
    """Convert text to speech."""
    engine.say(text)
    engine.runAndWait()


def read_news_from_file(file_path):
    """Read news headlines and descriptions from a text file and read them out loud."""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            lines = file.readlines()

        for index, line in enumerate(lines):
            # Assuming each line in the file is a headline or description
            description = line.strip()
            if description:  # Skip empty lines
                print(f'{index}: {description}')
                speak(f'{index}: {description}')

        speak("That's it for now. I'll update you in some time.")

    except FileNotFoundError:
        print(f"File not found: {file_path}")
        speak("The news file could not be found.")


if __name__ == "__main__":
    # Path to the text file containing news headlines and descriptions
    file_path = 'news.txt'  # Replace with the path to your text file

    while True:
        read_news_from_file(file_path)
        sleep(600)  # Sleep for 10 minutes
