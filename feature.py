# import playsound
# import eel
# @eel.expose
# def playAssistantSound():
#     music_dir = "frontend\\assets\\audio\\start_sound.mp3"
#     playsound(music_dir)

import eel
import pygame

# Initialize pygame mixer
pygame.mixer.init()

# Define the function to play sound
@eel.expose
def play_assistant_sound():
    sound_file = r"C:\Users\Lenovo\OneDrive\Desktop\checksum\frontend\assests\audio\start_sound.mp3"
    pygame.mixer.music.load(sound_file)
    pygame.mixer.music.play
import pyttsx3
import os

def say(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def play_assistant_sound():
    print("Checksum startup sound playing...")  