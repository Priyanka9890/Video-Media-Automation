# Image + Audio Video Automation (Slideshow Generator)

## Overview
This project is a **media automation system** that creates a video by combining:
- **One MP3 audio file**
- **Multiple images**

The images are displayed one by one as a slideshow and **loop repeatedly** until the audio finishes.
This pattern is commonly used in **YouTube automation**, devotional videos, podcasts, and motivational content.

The focus of this project is:
- Clear structure
- Safe failure
- Real-world media automation logic

---

## Folder Structure

```
media_video_generator/
│
├── input/
│   ├── images/
│   │   ├── img1.jpg
│   │   ├── img2.png
│   │   └── img3.jpg
│   │
│   ├── audio/
│   │   └── music.mp3
│
├── output/
│   │   └── final_video.mp4
│
├── logs/
│   │   └── automation.log
│
├── automation.py
└── README.md
```

---

## Requirements

- Python 3.8+
- FFmpeg (includes ffprobe)

### Install FFmpeg on Windows

Using winget:
```cmd
winget install --id=Gyan.FFmpeg -e
```

Verify installation:
```cmd
ffmpeg -version
ffprobe -version
```

---

## How to Run

1. Place **at least one image** inside:
```
input/images/
```

2. Place **exactly one MP3 file** inside:
```
input/audio/
```

3. Run the automation:
```cmd
python automation.py
```

4. Output video will be created at:
```
output/final_video.mp4
```

---

## What the Program Does

1. Validates FFmpeg availability
2. Checks required folders exist
3. Ensures:
   - At least one image exists
   - Exactly one MP3 exists
4. Creates a slideshow:
   - Each image shown for a fixed duration
   - Images repeat automatically
5. Stops video when audio ends
6. Writes logs for every step

---

## Design Decisions

| Decision | Reason |
|-------|-------|
| One MP3 only | Avoid ambiguity |
| Multiple images | Slideshow automation |
| Image looping | Match full audio duration |
| FFmpeg usage | Industry-standard media tool |
| Fixed resolution | Consistent output |

---

## Failure Behavior

The system **never crashes silently**.

If an error occurs:
- Clear error message is printed
- Error is logged to `logs/automation.log`
- Program exits safely

Examples:
- No images found
- More than one MP3 found
- FFmpeg not installed

---

## Logging

All actions are logged in:
```
logs/automation.log
```

---

## Example Successful Output

Console:
```
[SUCCESS] Slideshow video created successfully
```

Output:
```
output/final_video.mp4
```

---

## Edge Case Considered

**Very short audio file**
- Images still loop correctly
- FFmpeg `-shortest` flag ensures safe termination

---

## One Improvement for Scale

- Batch processing of multiple audio files
- Parallel video generation
- Cloud storage (S3 / GCS)
- Metadata-driven video creation

---

## Conclusion

This project demonstrates:
- Realistic media automation
- Safe validation and failure handling
- Clear ownership of design decisions
- Practical FFmpeg-based workflow

### 👨‍💻 Author

Created by **Priyanka Jyoti**