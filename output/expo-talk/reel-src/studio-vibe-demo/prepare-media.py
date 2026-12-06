"""Prepare the original recording's selected ranges for the HyperFrames timeline."""
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path
import shutil
import subprocess


PROJECT = Path(__file__).resolve().parent
RECORDING = PROJECT.parents[1] / "스튜디오 바이브코딩 시연.mp4"
REPO = PROJECT.parents[3]
ASSETS = PROJECT / "assets"


class CompositionMedia(HTMLParser):
    def __init__(self):
        super().__init__()
        self.clips = []

    def handle_starttag(self, tag, attributes):
        if tag == "video":
            self.clips.append(dict(attributes))


def prepare_clip(clip):
    destination = PROJECT / clip["src"]
    subprocess.run(
        [
            "ffmpeg", "-nostdin", "-v", "error", "-y",
            "-ss", clip["data-source-in"], "-i", str(RECORDING),
            "-t", clip["data-duration"], "-an", "-vf", f'crop={clip["data-crop"]}',
            "-c:v", "libx264", "-threads", "2", "-preset", "fast", "-crf", "16", "-g", "30",
            "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(destination),
        ],
        check=True,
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

    media = CompositionMedia()
    media.feed((PROJECT / "index.html").read_text(encoding="utf-8"))
    with ThreadPoolExecutor(max_workers=3) as executor:
        list(executor.map(prepare_clip, media.clips))


if __name__ == "__main__":
    main()
