"""Supertonic 검수표용 비교 음성을 audio/compare/ 에 만듭니다 (앱에서는 안 씀).
사용법: .venv/bin/python voice_compare.py --model-dir ~/supertonic/assets
조건: F2·0.9(기본) / M1·0.9(목소리 비교) / F2·1.2(속도 비교) / F2·0.9 + <breath>(태그 비교)
"""
import argparse
from pathlib import Path
from supertonic import TTS

p = argparse.ArgumentParser()
p.add_argument("--model-dir", required=True)
a = p.parse_args()

LINES = {
    "start": "많이 놀라고 경황이 없으시죠. 급하지 않아요. 차근차근 함께 볼게요. 무엇이 가장 궁금하신가요?",
    "avgcost": "이 앱의 예시로는 약 이백칠십만 원에서 칠백만 원 사이예요. 실제 금액은 장례식장마다 달라요.",
}
BREATH = {
    "start": "많이 놀라고 경황이 없으시죠. <breath> 급하지 않아요. 차근차근 함께 볼게요. <breath> 무엇이 가장 궁금하신가요?",
    "avgcost": "이 앱의 예시로는 약 이백칠십만 원에서 칠백만 원 사이예요. <breath> 실제 금액은 장례식장마다 달라요.",
}
CONDS = [("F2", 0.9, LINES, "F2_0.9"), ("M1", 0.9, LINES, "M1_0.9"), ("F2", 1.2, LINES, "F2_1.2"), ("F2", 0.9, BREATH, "F2_0.9_breath")]

tts = TTS(model="supertonic-3", model_dir=a.model_dir, auto_download=False)
out = Path(__file__).resolve().parent / "audio" / "compare"
out.mkdir(parents=True, exist_ok=True)
for voice, speed, lines, tag in CONDS:
    style = tts.get_voice_style(voice)
    for key, text in lines.items():
        wav, _ = tts.synthesize(text, voice_style=style, lang="ko", speed=speed)
        tts.save_audio(wav, str(out / f"{key}_{tag}.wav"))
        print("완료", f"{key}_{tag}")
