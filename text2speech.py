import speech_recognition as sr
import pyttsx3
from googletrans import Translator

def speak(text, language="en"):
    engine=pyttsx3.init()
    engine.setProperty("rate",150)
    voice=engine.getProperty("voices")
    if language=="en":
        engine.setProperty("voice", voices[0].id)
    else:
        engine.setProperty("voice", voices[1].id)

    engine.say(text)
    engine.runAndWait()

def speech_to_text():
    recongnizer=sr.Recognizer()
    with sr.Microphone() as source:
        print("please speak now in english")
        audio=recognizer.listen(source)
        try:
            print("recognising speech")
            text=recongnizer.recognize_google(audio,language="en-US")
            print("you said: ",text)
            return text
        except sr.UnknownValueError:
            print("could not understand the audio 😞")
        except sr.RequestError as e:
            print("API error", e)
        return ""
    
def translate_text(text,target_language="es"):
    translator=Translator()
    translation=translator.translate(text,dest=target_language)
    print("Translation text: ", translation.text)
    return translation.text
    
def display_language_options():
    print("available translation language are 1. hindi(hi) 2.telugu(te) 3.Gujarati(gu)")
    choice=input("please select target language number")
    language_dict={
        "1":"hi"
        "2":"te"
        "3":"gu"
        }
    return language_dict.get(choice,"es")

def main():
    target_language=display_language_options()
    original_text=speech_to_text()
    translate_text=translate_text(original_text,target_language=target_language)
    speak(translate_text, language="en")
    print("translation spoken out")

if __name__=="__main__":
    main()





    
