import sys, json
from faster_whisper import WhisperModel
src, lang, out = sys.argv[1:4]
m = WhisperModel("small", device="cpu", compute_type="int8")
segs, info = m.transcribe(src, language=lang, word_timestamps=True, vad_filter=False, beam_size=5)
words=[]
for s in segs:
    for w in s.words:
        words.append(dict(start=round(w.start,3), end=round(w.end,3), text=w.word))
json.dump(words, open(out,"w"), ensure_ascii=False)
print(len(words))
