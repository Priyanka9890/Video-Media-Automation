# Import os module to work with file paths and directories
import os

# Import sys module to exit the program safely
import sys

# Import subprocess to run external commands like ffmpeg
import subprocess

# Import logging to record logs into a file
import logging


# -------------------------------------------------
# Configuration Section
# -------------------------------------------------

# Get the absolute path of the current Python file
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Define path to input images folder
IMAGE_DIR = os.path.join(BASE_DIR, "input", "images")

# Define path to input audio folder
AUDIO_DIR = os.path.join(BASE_DIR, "input", "audio")

# Define path where output video will be stored
OUTPUT_DIR = os.path.join(BASE_DIR, "output")

# Define path where log files will be stored
LOG_DIR = os.path.join(BASE_DIR, "logs")

# Duration (in seconds) each image will be shown in slideshow
IMAGE_DURATION = 5

# Output video resolution (width x height)
VIDEO_RESOLUTION = "1280x720"

# Name of the final generated video file
OUTPUT_VIDEO = "final_video.mp4"

# Allowed image file extensions
IMAGE_EXTS = (".jpg", ".jpeg", ".png")

# Allowed audio file extensions
AUDIO_EXTS = (".mp3",)


# -------------------------------------------------
# Logging Setup
# -------------------------------------------------

# Create logs directory if it does not already exist
os.makedirs(LOG_DIR, exist_ok=True)

# Configure logging settings
logging.basicConfig(
    # Log file location
    filename=os.path.join(LOG_DIR, "automation.log"),
    # Log only INFO level and above
    level=logging.INFO,
    # Log message format with timestamp
    format="%(asctime)s - %(levelname)s - %(message)s"
)


# -------------------------------------------------
# Helper function for safe failure
# -------------------------------------------------

def fail_safe(msg):
    # Write error message to log file
    logging.error(msg)

    # Print error message to console
    print(f"[ERROR] {msg}")

    # Exit the program safely with error code
    sys.exit(1)


# -------------------------------------------------
# Check if ffmpeg is installed
# -------------------------------------------------

def check_ffmpeg():
    try:
        # Run 'ffmpeg -version' to verify ffmpeg installation
        subprocess.run(
            ["ffmpeg", "-version"],
            stdout=subprocess.DEVNULL,  # Suppress output
            stderr=subprocess.DEVNULL,  # Suppress error output
            check=True                  # Raise exception if command fails
        )
    except Exception:
        # If ffmpeg is not found, fail safely
        fail_safe("ffmpeg is not installed or not available in PATH")


# -------------------------------------------------
# Validate input folders and files
# -------------------------------------------------

def validate_inputs():
    # Check if images folder exists
    if not os.path.exists(IMAGE_DIR):
        fail_safe("Missing input/images folder")

    # Check if audio folder exists
    if not os.path.exists(AUDIO_DIR):
        fail_safe("Missing input/audio folder")

    # Get list of valid image files
    images = sorted([
        f for f in os.listdir(IMAGE_DIR)
        if f.lower().endswith(IMAGE_EXTS)
    ])

    # Get list of valid audio files
    audios = [
        f for f in os.listdir(AUDIO_DIR)
        if f.lower().endswith(AUDIO_EXTS)
    ]

    # Ensure at least one image exists
    if not images:
        fail_safe("No images found")

    # Ensure exactly one MP3 file exists
    if len(audios) != 1:
        fail_safe("Exactly one MP3 file is required")

    # Return validated image list and audio filename
    return images, audios[0]


# -------------------------------------------------
# Create slideshow video using ffmpeg
# -------------------------------------------------

def create_slideshow_video(images, audio):
    # Create output directory if it does not exist
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # Path to temporary ffmpeg concat file
    list_file = os.path.join(OUTPUT_DIR, "images.txt")

    # Create concat file for ffmpeg slideshow
    with open(list_file, "w") as f:
        for img in images:
            # Write image file path
            f.write(f"file '{os.path.join(IMAGE_DIR, img)}'\n")

            # Write duration for each image
            f.write(f"duration {IMAGE_DURATION}\n")

        # Repeat first image to avoid ffmpeg concat edge bug
        f.write(f"file '{os.path.join(IMAGE_DIR, images[0])}'\n")

    # Full output video path
    output_path = os.path.join(OUTPUT_DIR, OUTPUT_VIDEO)

    # Full audio file path
    audio_path = os.path.join(AUDIO_DIR, audio)

    # ffmpeg command to generate slideshow video
    cmd = [
        "ffmpeg",
        "-y",                       # Overwrite output file if exists
        "-stream_loop", "-1",       # Loop images infinitely
        "-f", "concat",             # Use concat demuxer
        "-safe", "0",               # Allow absolute file paths
        "-i", list_file,            # Input slideshow file
        "-i", audio_path,           # Input audio file
        "-c:v", "libx264",           # Video codec
        "-pix_fmt", "yuv420p",      # Compatible pixel format
        "-vf", f"scale={VIDEO_RESOLUTION}",  # Set video resolution
        "-c:a", "aac",              # Audio codec
        "-shortest",                # Stop video when audio ends
        output_path                 # Output file
    ]

    # Execute ffmpeg command
    subprocess.run(
        cmd,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        check=True
    )


# -------------------------------------------------
# Main execution function
# -------------------------------------------------

def main():
    # Log start of automation
    logging.info("Slideshow video automation started")

    # Verify ffmpeg availability
    check_ffmpeg()

    # Validate inputs and get files
    images, audio = validate_inputs()

    # Log selected inputs
    logging.info(f"Using audio: {audio}")
    logging.info(f"Using {len(images)} images")

    # Create the slideshow video
    create_slideshow_video(images, audio)

    # Log success
    logging.info("Video created successfully")

    # Print success message
    print("[SUCCESS] Slideshow video created successfully")


# -------------------------------------------------
# Entry point of the script
# -------------------------------------------------

# Ensure script runs only when executed directly
if __name__ == "__main__":
    main()
