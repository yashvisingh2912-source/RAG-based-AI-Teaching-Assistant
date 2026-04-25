from faster_whisper import WhisperModel
import json
import os
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"
os.makedirs("jsons", exist_ok=True)

audios = (os.listdir("audios"))
print("model loading")

model = WhisperModel("small",device="cpu",compute_type="int8")
print("model loaded")
for audio in audios:
    print(audio)
    if os.path.exists(f"jsons/{audio}.json"):
        print(f"skipping {audio} already processed.")
        continue
    segments,_ = model.transcribe(audio=f"audios/{audio}",
                              language = "en",
                              task="translate",
                              word_timestamps=False)
    chunks = []
    full_text =""
    for segment in segments:
        chunks.append({"title":audio,
                       "start":segment.start,
                       "end":segment.end,
                       "text":segment.text})
        full_text += segment.text
    chunks_with_metadata = {"chunks":chunks,
                            "text":full_text}
    
    with open(f"jsons/{audio}.json","w") as f:
        json.dump(chunks_with_metadata,f)