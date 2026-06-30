# youtube-blog-automation
A clean Python automation tool that downloads YouTube videos, runs local speech-to-text via OpenAI Whisper, and uses Gemini 2.5 Flash to automatically generate SEO-optimized blog posts and video chapters.
# YouTube to Blog Automation Tool

This is a lightweight Python script that automates the process of turning any YouTube video link into a fully formatted blog post and structured video timeline chapters. 

The pipeline runs efficiently on local hardware without expensive server-side video conversion bottlenecks.

## Features

* **Direct Media Fetching:** Uses `yt-dlp` to safely download the smallest available streaming profile to save data and speed up execution.
* **Local Transcription:** Runs open-source `OpenAI Whisper` locally on your CPU to convert speech to accurate text, easily handling regional accents.
* **AI Content Generation:** Uses the latest Google Gen AI SDK (`gemini-2.5-flash`) to analyze the transcript and structure markdown-ready blogs and interactive timestamps.
* **Auto Workspace Cleanup:** Safely deletes heavy video/audio downloads once the text processing finishes to preserve your local disk storage space.

## Prerequisites

Make sure you have Python installed, along with `ffmpeg` on your system.

Install the required production packages:
```bash
pip install google-genai yt-dlp openai-whisper
```

## Setup & Usage

1. Get a free API key from Google AI Studio.
2. Add your key to the `GOOGLE_API_KEY` variable inside `youtube_to_blog.py`.
3. Drop your target video link into the `video_url` variable.
4. Run the script:

```bash
python youtube_to_blog.py
```

Once finished, the pipeline saves your formatted content inside a clean text file named `final_content.txt` and automatically clears the media download buffer.

## Technologies Used

* Python 3.12
* `yt-dlp`
* `OpenAI Whisper`
* `google-genai` SDK (`gemini-2.5-flash`)

---
Feel free to open an issue or reach out if you want to collaborate on expanding this pipeline!
