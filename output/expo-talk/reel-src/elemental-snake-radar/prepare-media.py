"""Cut the 44.4s Elemental Snake recording down to a 10s clip and gather fonts and GSAP."""
from pathlib import Path
import shutil
import subprocess


PROJECT = Path(__file__).resolve().parent
RECORDING = PROJECT.parents[1] / "엘리멘탈스네이크.mp4"
REPO = PROJECT.parents[3]
ASSETS = PROJECT / "assets"

# 원본 1~27초(수소부터 탄소까지 여섯 원소를 차례로 먹는 구간)를 2.6배속으로 10초에 담는다.
# 41초 무렵의 게임 오버 장면은 쓰지 않는다.
PLAY_IN, PLAY_OUT, SPEED, LENGTH = 1.0, 27.0, 2.6, 10
# 932×588 화면 가운데의 점수·원소 순서 탭·게임판만 잘라 높이 1000으로 키운다(바탕은 #08101c 단색)
BOARD = "520:572:196:8"
HEIGHT = 1000

FILTER = (
    f"[0:v]crop={BOARD},trim={PLAY_IN}:{PLAY_OUT},setpts=(PTS-STARTPTS)/{SPEED},fps=30,"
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
            str(ASSETS / "elemental-snake.mp4"),
        ],
        check=True,
    )


if __name__ == "__main__":
    main()
