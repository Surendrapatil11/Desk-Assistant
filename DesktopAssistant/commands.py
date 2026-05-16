import datetime
from urllib import response
from xml.sax import handler

from sqlalchemy import text

def cmd_time (assistant,db,settings,text):
    now = datetime.datetime.now()
    return"It is{now.strftime('%I:%M %p')}."

def cmd_joke(assistant,db,settings,text):
    return "Why did the programmer quit? No arrays!"

COMMAND_TABLE = [
    (["What time","current time"],cmd_time),
    (["joke","funny"],cmd_joke),
]

class CommandRouter:
    def __init__(self,assistand,db,settings):
        self.assistant=assistant
        self.db=db
        self.settings=settings
    def handle(self,text):
        for keyboards,hamdler in COMMAND_TABLE:
            if any(kw in text for kw in keyboards):
                responce = handler(self.assistant,sel.db,self.settings,text)
                if response:
                    self.assistant.speak(response)
                    return
                self.assistant.speak("I did't understand that.")
