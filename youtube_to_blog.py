import os
import whisper
from yt_dlp import YoutubeDL
from google import genai

GOOGLE_API_KEY = "AQ.Ab8RN6JTccZwd-Sjvyk97Xy38eXIpHPvjzNUqq5E1MWGdMmgOg"

client = genai.Client(api_key=GOOGLE_API_KEY)

def download_audio(youtube_url):
    print("⏳ Extracting video from YouTube...")
    ydl_opts = {
        'format': 'worstvideo+bestaudio/best',
        'outtmpl': 'downloaded_file.%(ext)s', 
        'quiet': True
    }
    with YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(youtube_url, download=True)
        filename = ydl.prepare_filename(info)
    print(f"✅ Video downloaded to: {filename}")
    return filename

def transcribe_audio(audio_path):
    print("⏳ Running speech-to-text with Whisper...")
    model = whisper.load_model("base")
    result = model.transcribe(audio_path, verbose=False)
    print("✅ Transcription finished.")
    return result["text"]

def generate_blog_and_timestamps(transcript):
    print("⏳ Creating blog post and chapters with Gemini...")
    
    prompt = f"""
    You are an expert digital content repurposer. Below is the raw transcript of a video.
    Please generate two specific assets:
    1. A well-structured, engaging Blog Post (complete with introduction, subheadings, and a conclusion) based on the transcript.
    2. High-quality, SEO-optimized video timestamps/chapters (e.g., 00:00 - Introduction) picking key context shifts.
    
    Transcript:
    {transcript}
    """
    
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=prompt,
    )
    
    return response.text

if __name__ == "__main__":
    video_url = "https://youtube.com/shorts/KyQ6VeywlSI?si=oOHMozvBXnDAuSKd"
    
    try:
        media_file = download_audio(video_url)
        full_transcript = transcribe_audio(media_file)
        final_output = generate_blog_and_timestamps(full_transcript)
        
        output_filename = "final_content.txt"
        with open(output_filename, "w", encoding="utf-8") as f:
            f.write(final_output)
            
        print(f"\n🎉 Process finished! Output file saved: '{output_filename}'")
        
        if os.path.exists(media_file):
            os.remove(media_file)
            print("🧹 Cleaned temporary download file.")
            
    except Exception as e:
        print(f"❌ Script failed: {str(e)}")
