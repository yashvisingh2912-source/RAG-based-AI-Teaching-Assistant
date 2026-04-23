import whisper
import json

model = whisper.load_model("large-v2",download_root="./models")
print("model loaded")

result = model.transcribe(audio="audios/sample_audio.mp3",
                          language = "english",
                          task="translate",
                          word_timestamps=False)

# print(result["segments"])
chunks = []
for segment in result["segments"]:
    chunks.append({"start":segment["start"],
                   "end":segment["end"],
                   "text":segment["text"]})
print(chunks)
with open("output.json","w") as f:
    json.dump(chunks,f)
