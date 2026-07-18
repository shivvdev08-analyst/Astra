from app.voice.speech_to_text import SpeechToText

stt = SpeechToText()

text = stt.listen()

print("\nYou said:")
print(text)