from modules.speech_recognization import SpeechRecognizer
from modules.text_to_speech import TextToSpeech
from commands import CommandRouter

class Assistant:
    def __init__(self,db,):
        self.name="Shaddow"
        self.tts =TextToSpeech()
        self.recognizer =SpeechRecognizer()
        self.router = CommandRouter(self,db,{})

        def speak(self,text):
            print(f"Shaddow: {text}")
            self.tts.speak(text)

            def listen(self):
                return self.recognizer.listen()
            
            def run (self):
                self.speak("Hello I am shaddow . How can i help you?")
                while True:
                    text = input("You: ").strip().lower()
                    if text in ["quit","exit"]:
                        break
                    self.router.handle(text)
