import pyjokes

# print("Printing Jokes...")

"""This line prints a random joke"""

joke=pyjokes.get_joke()
print(joke)

import pyttsx3
engine = pyttsx3.init()
engine.say("Please please underline where to laugh!")
engine.runAndWait()

