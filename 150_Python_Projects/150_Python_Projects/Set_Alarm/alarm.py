import datetime
import os
import re
import winsound  # Use winsound for playing audio on Windows


def replace_whitespace_in_filenames(directory, file_list, sub_path=""):
    """Replace whitespace in filenames with underscores in a given directory."""
    for file_name in file_list:
        if " " in file_name:
            new_name = file_name.replace(" ", "_")
            os.rename(
                os.path.join(directory, sub_path, file_name),
                os.path.join(directory, sub_path, new_name)
            )


def format_filename(file_name):
    """Format filename by capitalizing words and removing file extension."""
    return ' '.join(map(str.capitalize, file_name[:-4].split('_')))


def set_alarm():
    """Set an alarm based on user input for time and music selection."""
    alarm_set = False
    time_error = True

    # Get and validate user input for alarm time
    while time_error:
        user_time_input = ":".join(map(lambda x: str(x).zfill(2), input("\nSet the alarm time (e.g. 01:10): ").split(":")))

        if re.match(r"^[0-9]{2}:[0-9]{2}$", user_time_input):
            alarm_time = f"{user_time_input}:00.000000"
            time_error = False
        else:
            print(">>> Error: Invalid time format! Please try again!\n")

    current_directory = os.path.dirname(os.path.realpath(__file__))
    music_folder = os.path.join(current_directory, "musics")

    replace_whitespace_in_filenames(current_directory, os.listdir(music_folder), "musics")

    music_files = os.listdir(music_folder)
    if len(music_files) < 1:
        print(">>> Error: No music found in the 'musics' folder! Please add music first!\n")
        exit()

    if len(music_files) == 1:
        print(">> Alarm music set to default --> " + format_filename(music_files[0]))
        chosen_music = music_files[0]

    else:
        selection_error = True
        while selection_error:
            try:
                print("\nSelect an alarm music:\n")
                for idx in range(1, len(music_files) + 1):
                    print(f"{idx}. {format_filename(music_files[idx - 1])}")

                user_choice = int(input("\nEnter the index of the music (e.g. 1): "))
                chosen_music = music_files[user_choice - 1]
                print(">> Alarm music set to --> " + format_filename(chosen_music))
                selection_error = False

            except (ValueError, IndexError):
                print(">>> Error: Invalid index! Please try again!\n")

    print(f"\n>>> Alarm set for {user_time_input}! Please don't close the program! <<<")

    while not alarm_set:
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        if current_time >= user_time_input:
            alarm_set = True
            # Play the audio file using winsound
            audio_file_path = os.path.join(music_folder, chosen_music)
            try:
                if os.path.isfile(audio_file_path):
                    winsound.PlaySound(audio_file_path, winsound.SND_FILENAME)
                else:
                    print(">>> Error: Audio file not found!")
            except Exception as e:
                print(f">>> Error: {str(e)}")
            print(">>> Alarm ringing! Closing the program!! Goodbye!!! <<<")


def print_header(title):
    """Prints a formatted header for the program."""
    print("")
    print("###########################".center(os.get_terminal_size().columns))
    print(f"###### {title} ######".center(os.get_terminal_size().columns))
    print("###########################".center(os.get_terminal_size().columns))


if __name__ == "__main__":
    print_header("Alarm Program")
    set_alarm()
