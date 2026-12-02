"""곁 안내 음성을 Supertonic 3로 만들어 audio/ 폴더에 저장합니다.
사용법: 수업에서 만든 가상환경을 켠 뒤
  python make_voice.py --model-dir "supertonic/assets 폴더 경로"
"""
import argparse, json, re
from pathlib import Path
from supertonic import TTS

p = argparse.ArgumentParser()
p.add_argument("--model-dir", required=True)
p.add_argument("--voice", default="F2")
p.add_argument("--speed", type=float, default=0.9)
p.add_argument("--only", default="", help="쉼표로 구분한 id만 만들기 (예: start,picks)")
a = p.parse_args()

here = Path(__file__).resolve().parent
html = (here / "index.html").read_text(encoding="utf-8")
block = re.search(r"const VOICE=\{(.*?)\};", html, re.S).group(1)
lines = re.findall(r"(\w+):'([^']*)'", block)
if a.only:
    want = set(a.only.split(","))
    lines = [x for x in lines if x[0] in want]

tts = TTS(model="supertonic-3", model_dir=a.model_dir, auto_download=False)
style = tts.get_voice_style(a.voice)
out = here / "audio"
out.mkdir(exist_ok=True)
for key, text in lines:
    wav, _ = tts.synthesize(text, voice_style=style, lang="ko", speed=a.speed)
    tts.save_audio(wav, str(out / f"{key}.wav"))
    print("완료", key, text)
print(len(lines), "개 생성")
