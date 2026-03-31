import speech_recognition as sr
import pyttsx3
import wikipedia
import datetime
import webbrowser

#Text to speech engine

def speak(text):
    engine = pyttsx3.init('sapi5')#sapi5 - default voice engine for windows
    engine.setProperty('rate', 170)
    engine.say(text)
    engine.runAndWait()
   
#Speech to text function
def take_command():
      r = sr.Recognizer()

      with sr.Microphone() as source:
            print("Listening...")
            r.pause_threshold = 1
            audio = r.listen(source)

            try:
                  print("Recognizing...")
                  command = r.recognize_google(audio,
                                               language = "en-in")
                  print("You said:", command)
            except Exception:
                  print("Say that again please...")
                  return None
            
      return command.lower()      

#Greeting function
def wish():
      hour = int(datetime.datetime.now().hour)
      
      if hour >= 0 and hour < 12:
            speak("Good Morning")
      elif hour >= 12 and hour <18:
            speak("Good Afternoon")
      else:
            speak("Good Evening")

      speak("Hello I am your voice assistant")
      

#main program
if __name__ == "__main__":
      wish()
      
      while True:
            query = take_command()

            if query is None:
                  continue

            #wikipedia search
            if "wikipedia" in query:
                  speak("Searching wikipedia...")
                  query = query.replace("wikipedia","")
                  if query == "":
                        speak("Sorry..,No search term provided, please say again")
                        continue
                  try:
                        results = wikipedia.summary(query,sentences = 2)
                        speak("According to wikipedia")
                        print(results)
                        speak(results)
                        
                  except Exception:
                        speak("Sorry, I couldn't find any results for your query")

            #Time
            elif "time" in query:
                  time = datetime.datetime.now().strftime("%H:%M")
                  speak(f"The time is {time}")      

            #open youtube
            elif "youtube" in query:
                  speak("Opening youtube")
                  webbrowser.open("https://www.youtube.com")

            #open google
            elif "google" in query:
                  speak("Opening google")
                  webbrowser.open("https://www.google.com")

            #exit
            elif "exit" in query  or "stop" in query:
                  speak("Ok, Goodbye") 
                  break          

   