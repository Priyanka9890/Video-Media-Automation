import os
import sys
import subprocess
import logging

# -------------------------------------------------
# Configuration
# -------------------------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

IMAGE_DIR = os.path.join(BASE_DIR, "input", "images")
AUDIO_DIR = os.path.join(BASE_DIR, "input", "audio")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
LOG_DIR = os.path.join(BASE_DIR, "logs")

IMAGE_DURATION = 5          # seconds per image
VIDEO_RESOLUTION = "1280x720"
OUTPUT_VIDEO = "final_video.mp4"

IMAGE_EXTS = (".jpg", ".jpeg", ".png")
AUDIO_EXTS = (".mp3",)

# -------------------------------------------------
# Logging
# -------------------------------------------------
os.makedirs(LOG_DIR, exist_ok=True)

logging.basicConfig(
    filename=os.path.join(LOG_DIR, "automation.log"),
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def fail_safe(msg):
    logging.error(msg)
    print(f"[ERROR] {msg}")
    sys.exit(1)

def check_ffmpeg():
    try:
        subprocess.run(
            ["ffmpeg", "-version"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=True
        )
    except Exception:
        fail_safe("ffmpeg is not installed or not available in PATH")

def validate_inputs():
    if not os.path.exists(IMAGE_DIR):
        fail_safe("Missing input/images folder")

    if not os.path.exists(AUDIO_DIR):
        fail_safe("Missing input/audio folder")

    images = sorted([f for f in os.listdir(IMAGE_DIR) if f.lower().endswith(IMAGE_EXTS)])
    audios = [f for f in os.listdir(AUDIO_DIR) if f.lower().endswith(AUDIO_EXTS)]

    if not images:
        fail_safe("No images found")

    if len(audios) != 1:
        fail_safe("Exactly one MP3 file is required")

    return images, audios[0]

def create_slideshow_video(images, audio):
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    list_file = os.path.join(OUTPUT_DIR, "images.txt")

    # Create ffmpeg concat list
    with open(list_file, "w") as f:
        for img in images:
            f.write(f"file '{os.path.join(IMAGE_DIR, img)}'\n")
            f.write(f"duration {IMAGE_DURATION}\n")
        # repeat first image to avoid ffmpeg concat bug
        f.write(f"file '{os.path.join(IMAGE_DIR, images[0])}'\n")

    output_path = os.path.join(OUTPUT_DIR, OUTPUT_VIDEO)
    audio_path = os.path.join(AUDIO_DIR, audio)

    cmd = [
        "ffmpeg",
        "-y",
        "-stream_loop", "-1",
        "-f", "concat",
        "-safe", "0",
        "-i", list_file,
        "-i", audio_path,
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        "-vf", f"scale={VIDEO_RESOLUTION}",
        "-c:a", "aac",
        "-shortest",
        output_path
    ]

    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)

def main():
    logging.info("Slideshow video automation started")

    check_ffmpeg()
    images, audio = validate_inputs()

    logging.info(f"Using audio: {audio}")
    logging.info(f"Using {len(images)} images")

    create_slideshow_video(images, audio)

    logging.info("Video created successfully")
    print("[SUCCESS] Slideshow video created successfully")

if __name__ == "__main__":
    main()
