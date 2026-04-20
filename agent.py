import speech_recognition as sr

# Initialize recognizer
recognizer = sr.Recognizer()

# Use microphone
with sr.Microphone() as source:
    print("Speak something...")
    recognizer.adjust_for_ambient_noise(source)
    
    audio = recognizer.listen(source)

try:
    # Convert speech to text
    text = recognizer.recognize_google(audio)
    # print("You said:", text)

except sr.UnknownValueError:
    print("Could not understand audio")

except sr.RequestError:
    print("API unavailable or internet issue")

####


from langchain_google_genai import ChatGoogleGenerativeAI
import os
from dotenv import load_dotenv


load_dotenv()


llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite")

# 3. Get a response
from langchain_core.messages import SystemMessage, HumanMessage

# Define the persona
messages = [
    SystemMessage(content="You are a helpful, witty AI assistant. Keep your answers concise for voice output."),
    HumanMessage(content=text)
]

response = llm.invoke(messages)

# print(response.content)



####


from gtts import gTTS
from playsound import playsound

text = response.content
tts = gTTS(text=text, lang='en')
tts.save("output.mp3")

playsound("output.mp3")