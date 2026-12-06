"""Cut the 111s Type Storm recording down to a 10s clip and gather fonts and GSAP."""
from pathlib import Path
import shutil
import subprocess


PROJECT = Path(__file__).resolve().parent
RECORDING = PROJECT.parents[1] / "타입스톰.mp4"
REPO = PROJECT.parents[3]
ASSETS = PROJECT / "assets"

# 항공모함 보스전의 세 장면을 이어 붙인다: (원본 시작, 원본 끝, 배속)
SCENES = [
    (70.5, 74.5, 2.0),     # CARRIER INBOUND 경고(71초)와 보스 등장(73초)
    (77.5, 83.0, 1.8),     # 코어가 열리고 냉장고·편지·공책을 입력해 공격
    (105.5, 111.15, 1.15), # 마지막 단어 '왕국', 보스 폭발(107초), 업그레이드 카드(110초)
]
LENGTH = 10
# 1846×932 녹화에서 전투기를 가운데 두고 1243×932를 잘라 1440×1080(왼쪽 75%)으로 키운다
CROP = "1243:932:301:0"
SIZE = "1440:1080"


def scene_filter():
    parts = [f"[0:v]crop={CROP},split={len(SCENES)}" + "".join(f"[s{i}]" for i in range(len(SCENES))) + ";"]
    for i, (start, end, speed) in enumerate(SCENES):
        parts.append(f"[s{i}]trim={start}:{end},setpts=(PTS-STARTPTS)/{speed}[c{i}];")
    parts.append("".join(f"[c{i}]" for i in range(len(SCENES))) + f"concat=n={len(SCENES)}:v=1:a=0,fps=30,")
    parts.append(
        f"tpad=stop_mode=clone:stop_duration={LENGTH},trim=duration={LENGTH},setpts=PTS-STARTPTS,"
        f"scale={SIZE}:flags=lanczos[v]"
    )
    return "".join(parts)


def main():
    if not RECORDING.is_file():
        raise SystemExit(f"원본 녹화 파일이 필요합니다. {RECORDING}")

    ASSETS.mkdir(exist_ok=True)
    fonts = ASSETS / "fonts"
    shutil.copytree(REPO / "public/fonts/pretendard", fonts, dirs_exist_ok=True)
    css = (REPO / "src/app/fonts.css").read_text(encoding="utf-8")
    (fonts / "pretendard.css").write_text(
        css.replace("url(/fonts/pretendard/", "url("), encoding="utf-8"
    )
    shutil.copyfile(
        PROJECT.parent / "coding-demo/ai-code-diff/gsap.min.js",
        ASSETS / "gsap.min.js",
    )

    subprocess.run(
        [
            "ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(RECORDING),
            "-filter_complex", scene_filter(), "-map", "[v]", "-an",
            "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-g", "30",
            "-pix_fmt", "yuv420p", "-movflags", "+faststart",
            str(ASSETS / "type-storm.mp4"),
        ],
        check=True,
    )


if __name__ == "__main__":
    main()
