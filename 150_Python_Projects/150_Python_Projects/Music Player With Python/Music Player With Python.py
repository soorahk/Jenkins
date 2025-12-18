import pygame
import tkinter as tk
from tkinter.filedialog import askdirectory
import os

# Initialize the main window
app = tk.Tk()
app.title("Music Player")
app.geometry("450x350")

# Ask user to select a directory
directory = askdirectory()
os.chdir(directory)
music_files = os.listdir()

# Create and populate the listbox with music files
playlist = tk.Listbox(app, font="Helvetica 12 bold", bg='yellow', selectmode=tk.SINGLE)
for music_file in music_files:
    playlist.insert(tk.END, music_file)

# Initialize pygame mixer
pygame.init()
pygame.mixer.init()

def play_music():
    """Play the selected music file."""
    selected_song = playlist.get(tk.ACTIVE)
    pygame.mixer.music.load(selected_song)
    song_title.set(selected_song)
    pygame.mixer.music.play()

def stop_music():
    """Stop the music."""
    pygame.mixer.music.stop()

def pause_music():
    """Pause the music."""
    pygame.mixer.music.pause()

def unpause_music():
    """Unpause the music."""
    pygame.mixer.music.unpause()

# Create and place buttons
play_button = tk.Button(app, width=10, height=2, font="Helvetica 12 bold", text="Play", command=play_music, bg="blue", fg="white")
stop_button = tk.Button(app, width=10, height=2, font="Helvetica 12 bold", text="Stop", command=stop_music, bg="red", fg="white")
pause_button = tk.Button(app, width=10, height=2, font="Helvetica 12 bold", text="Pause", command=pause_music, bg="purple", fg="white")
unpause_button = tk.Button(app, width=10, height=2, font="Helvetica 12 bold", text="Unpause", command=unpause_music, bg="orange", fg="white")

# Create and place label to show the song title
song_title = tk.StringVar()
title_label = tk.Label(app, font="Helvetica 12 bold", textvariable=song_title)

# Pack widgets
title_label.pack()
play_button.pack(fill="x")
stop_button.pack(fill="x")
pause_button.pack(fill="x")
unpause_button.pack(fill="x")
playlist.pack(fill="both", expand=True)

# Run the application
app.mainloop()
