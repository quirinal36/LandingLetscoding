"""Cut the 22.9s Keycap Castle recording down to a 10s clip and gather fonts and GSAP."""
from pathlib import Path
import shutil
import subprocess


PROJECT = Path(__file__).resolve().parent
RECORDING = PROJECT.parents[1] / "키캡캐슬.mp4"
REPO = PROJECT.parents[3]
ASSETS = PROJECT / "assets"

# 원본 0~1초는 브라우저 툴팁이 떠 있어 버린다. 1~19.4초(키캡을 밟고 오르는 구간)는 3배속,
# 19.4초부터 끝(젤리성 도착과 축하)까지는 원래 속도, 마지막 프레임을 붙잡아 10초를 채운다.
CLIMB_IN, CASTLE_IN, CLIMB_SPEED, LENGTH = 1.0, 19.4, 3, 10
HEIGHT = 1080  # 1014×706을 높이 1080에 맞춰 1552×1080으로 키운다

# 오른쪽 위 소리·다시하기 버튼은 패널 아래에서 비쳐 보이므로 주변 하늘색으로 지운다
HUD_BUTTONS = "x=912:y=6:w=96:h=50"

FILTER = (
    f"[0:v]delogo={HUD_BUTTONS},split[s1][s2];"
    f"[s1]trim={CLIMB_IN}:{CASTLE_IN},setpts=(PTS-STARTPTS)/{CLIMB_SPEED}[climb];"
    f"[s2]trim=start={CASTLE_IN},setpts=PTS-STARTPTS[castle];"
    "[climb][castle]concat=n=2:v=1:a=0,fps=30,"
    f"tpad=stop_mode=clone:stop_duration={LENGTH},trim=duration={LENGTH},setpts=PTS-STARTPTS,"
    f"scale=-2:{HEIGHT}:flags=lanczos[v]"
)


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
            "-filter_complex", FILTER, "-map", "[v]", "-an",
            "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-g", "30",
            "-pix_fmt", "yuv420p", "-movflags", "+faststart",
            str(ASSETS / "keycap-castle.mp4"),
        ],
        check=True,
    )


if __name__ == "__main__":
    main()
