import whisper
#import os
#print(os.getcwd())
model = whisper.load_model("base")

result = model.transcribe("t.wav")
print(result["text"])