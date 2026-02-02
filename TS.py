import pyttsx3

def text_to_speech(text, voice_type='female', save_audio=False):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    engine.setProperty('volume', 1.0)

    voices = engine.getProperty('voices')
    if voice_type == 'male':
        engine.setProperty('voice', voices[0].id)
    else:
        engine.setProperty('voice', voices[1].id)

    if save_audio:
        engine.save_to_file(text, 'output.mp3')
        engine.runAndWait()
        print("Audio saved as output.mp3")
    else:
        engine.say(text)
        engine.runAndWait()

text = input("Enter text: ")
voice = input("Choose voice (male/female): ").lower()
save = input("Save audio? (yes/no): ").lower()

text_to_speech(
    text,
    voice_type=voice,
    save_audio=(save == 'yes')
)
