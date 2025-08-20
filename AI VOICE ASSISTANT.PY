import speech_recognition as sr
import webbrowser
import time
import playsound
import os
import random
from gtts import gTTS
from time import ctime
import sys

r = sr.Recognizer()

def record_audio(ask=False):
    with sr.Microphone() as source:
        if ask:
            Hello_speak(ask)
        audio = r.listen(source)
        voice_data = ''
        try:
            voice_data = r.recognize_google(audio)
        except sr.UnknownValueError:
            Hello_speak('Sorry, I did not get that')
        except sr.RequestError:
            Hello_speak('Sorry, my speech service is down')
        return voice_data
    
def Hello_speak(audio_string):
    tts = gTTS(text=audio_string, lang='en')
    r_num = random.randint(1, 1000000000000)
    audio_file = 'audio-' + str(r_num) + '.mp3'
    tts.save(audio_file)
    playsound.playsound(audio_file)
    print(audio_string)
    os.remove(audio_file)

def respond(voice_data):
    if 'what is your name' in voice_data:
        Hello_speak("my name is HELLO")
    elif 'what time is it' in voice_data:
        Hello_speak(ctime())
    elif 'search' in voice_data:
        search = record_audio('what do you want to search for?')
        url = 'https://google.com/search?q=' + search
        webbrowser.open(url)
        Hello_speak('Here is what I found for ' + search)
    elif 'find location' in voice_data:
        location = record_audio('what is the location?')
        url = 'https://google.nl/maps/place/' + location + '/&amp'
        webbrowser.open(url)
        Hello_speak('The location of ' + location)
    elif 'exit' in voice_data:
        Hello_speak("Goodbye!")
        sys.exit()

time.sleep(1)
Hello_speak('How can I help you ?')
while 1:
    voice_data = record_audio()
    respond(voice_data)