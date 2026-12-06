"""Cut the 22.5s Bezier Rider recording down to a 10s clip and gather fonts and GSAP."""
from pathlib import Path
import shutil
import subprocess


PROJECT = Path(__file__).resolve().parent
RECORDING = PROJECT.parents[1] / "베지에라이더.mp4"
REPO = PROJECT.parents[3]
ASSETS = PROJECT / "assets"

# 원본 7.5~19.3초(두 번째·세 번째 곡선을 그리고 고치는 구간)는 2배속,
# 19.3초부터 끝(공이 굴러가 CLEAR)까지는 원래 속도, 마지막 프레임을 붙잡아 10초를 채운다.
DRAW_IN, RUN_IN, DRAW_SPEED, LENGTH = 7.5, 19.3, 2, 10
WIDTH = 1504  # 1132×702(가장자리 4px 크롭 뒤)를 1504×932로 키운다

FILTER = (
    "[0:v]crop=iw-8:ih-8:4:4,split[s1][s2];"
    f"[s1]trim={DRAW_IN}:{RUN_IN},setpts=(PTS-STARTPTS)/{DRAW_SPEED}[draw];"
    f"[s2]trim=start={RUN_IN},setpts=PTS-STARTPTS[run];"
    "[draw][run]concat=n=2:v=1:a=0,fps=30,"
    f"tpad=stop_mode=clone:stop_duration={LENGTH},trim=duration={LENGTH},setpts=PTS-STARTPTS,"
    f"scale={WIDTH}:-2:flags=lanczos[v]"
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
            str(ASSETS / "bezier-rider.mp4"),
        ],
        check=True,
    )


if __name__ == "__main__":
    main()
