"""Install an external module and use it to perform an operation of your interest."""
"""Open terminal in VS Code and run: py -3 -m pip install pyjokes"""

import pyjokes

try:
    import pyttsx3
except Exception:
    pyttsx3 = None

def main():
    joke = pyjokes.get_joke()
    print(joke)
    if pyttsx3:
        try:
            engine = pyttsx3.init()
            engine.say(joke)
            engine.runAndWait()
        except Exception as e:
            print("TTS error:", e)

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("Error:", e)