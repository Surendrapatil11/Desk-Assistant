import speech_recognization as sr

class SpeechRecognizer:
    
    def_.recoginizer = sr.Rcognizer()

    def listen(self):
        with sr.Microphone() as source:
            print("listening...")
            audio =recognizer.recognizer_google(audio)