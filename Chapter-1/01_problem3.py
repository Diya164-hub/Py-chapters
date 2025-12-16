""" Imstall an external module and use it
to perform an operation of you interest. """
"""open terminal on vs code and write 
pip install pyttsx3 and enter"""

# ...existing code...
import pyttsx3

def main():
    engine = pyttsx3.init()
    engine.say("""Twinkle, twinkle, little star,
How I wonder what you are!
Up above the world so high,
Like a diamond in the sky.
... (rest of poem) ...
Twinkle, twinkle, little star""")
    engine.runAndWait()

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("Error:", e)
# ...existing code...