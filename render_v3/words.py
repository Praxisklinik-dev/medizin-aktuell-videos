import sys, json, os
from faster_whisper import WhisperModel
asr = WhisperModel("small", device="cpu", compute_type="int8"); res = []
for p in sys.argv[2:]:
    segs, _ = asr.transcribe(p, language=os.environ.get("WORDS_LANG", "de"), word_timestamps=True, beam_size=1)
    res.append([[w.start, w.end] for sg in segs for w in sg.words])
json.dump(res, open(sys.argv[1], "w"))
