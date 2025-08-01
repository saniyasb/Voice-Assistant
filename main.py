import eel
import speech_recognition as sr
import pyttsx3
import webbrowser
import datetime
import os
from backend.feature import *
from backend.command import *

# Initialize frontend
eel.init("frontend")

# Play welcome sound
play_assistant_sound()


if __name__ == '__main__':
    print('Starting Checksum...')
    say("Hello, I am Checksum AI")

    while True:
        query = take_command().lower()

        # Website opening commands
        sites = [
            ["youtube", "https://www.youtube.com"],
            ["wikipedia", "https://www.wikipedia.org"],
            ["google", "https://www.google.co.in"],
            ["canva", "https://www.canva.com/en_in"],
            ["whatsapp", "https://web.whatsapp.com"],
            ["netflix", "https://www.netflix.com"],
            ["amazon prime", "https://www.primevideo.com"],
            ["hotstar", "https://www.hotstar.com/in"],
            ["zee5", "https://www.zee5.com"]
        ]

        # Open websites based on voice command
        for site in sites:
            if f"open {site[0]}" in query:
                webbrowser.open(site[1])
                say(f"Opening {site[0]}, sir...")

        # Handle YouTube-related commands (searching for movies, songs, cartoons, coding channels)
        if "on youtube" in query:
            # Remove "on youtube" from the query
            search_query = query.replace("on youtube", "").strip()

            # Check if the query mentions a movie
            if "movie" in query:
                say(f"Searching {search_query} on YouTube...")
                webbrowser.open(f"https://www.youtube.com/results?search_query={search_query}+full+movie")
            
            # Check if the query mentions a song
            elif "song" in query:
                say(f"Searching {search_query} on YouTube...")
                webbrowser.open(f"https://www.youtube.com/results?search_query={search_query}+lyrics")
            
            # Check if the query mentions a cartoon
            elif "cartoon" in query:
                say(f"Searching {search_query} on YouTube...")
                webbrowser.open(f"https://www.youtube.com/results?search_query={search_query}+cartoon")
            
            # Check if the query mentions a coding channel
            elif "coding channel" in query:
                say(f"Searching best coding channels for {search_query} on YouTube...")
                webbrowser.open(f"https://www.youtube.com/results?search_query={search_query}+coding+channel")

        # Open your local website in Edge
        if "open my website" in query:
            say("Launching your website now.")
            os.system('start msedge.exe --app="http://127.0.0.1:5500/frontend/index.html"')
            eel.start("index.html", mode=None, host="localhost", block=True)

        # Time command
        if "the time" in query:
            now = datetime.datetime.now()
            hour = now.strftime("%H")
            minute = now.strftime("%M")
            say(f"Mam, the time is {hour} bajjke {minute} minutes")

        # Play music
        if "play music" in query:
            music_path = r"C:\Users\Lenovo\Downloads\Aaj Ki Raat (Stree 2) - Madhubanti Bagchi, Divya Kumar, Sachin -Jigar(MixJio.In).mp3"
            say("Playing your song now.")
            os.startfile(music_path)



