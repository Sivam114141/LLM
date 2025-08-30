import speech_recognition as sr
r = sr.Recognizer()

while True:
    try:
        with sr.Microphone() as source:
            print("I'm Listening...")
            audio = r.listen(source)
            text = r.recognize_google(audio)
            text = text.lower()
            print(f'I recognized: {text}')
    except:
        print("Sorry aint catch anything..!")
        r = sr.Recognizer()
        continue