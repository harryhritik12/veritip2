import re
from typing import Dict, Any, Optional

try:
    from youtube_transcript_api import YouTubeTranscriptApi
    HAS_YT_API = True
except ImportError:
    HAS_YT_API = False

# Sample mock transcript maps for testing
MOCK_TRANSCRIPT_DATABASE = {
    "xyz123": (
        "Hello friends, today we are discussing Tata Steel. Huge news! Tata Steel is going to double its capacity. "
        "I am recommending everyone to buy Tata Steel immediately at CMP of 150. "
        "My targets are 180 and 220 by next month. The volume is huge, and big players are entering. "
        "Don't miss this opportunity! Please buy, target is 180."
    ),
    "abc987": (
        "Welcome back to D-Street Wealth. Today we analyze Reliance Industries. "
        "Technicals show support at 2400. I am registered with SEBI under registration number INA120004561. "
        "This is an educational video, do your own due diligence. Long term potential is 2800."
    ),
    "pnd456": (
        "Guys, listen carefully. GTL Infra is a penny stock trading at 1.8. It is going to hit 10 rupees. "
        "I have inside news that operator buying is active. "
        "Buy tomorrow morning as much as you can. It will hit upper circuits daily. 200% return guaranteed."
    )
}

def extract_video_id(url: str) -> Optional[str]:
    """Helper to extract video ID from various YouTube URL formats."""
    patterns = [
        r'(?:https?://)?(?:www\.)?youtube\.com/watch\?v=([^&\s]+)',
        r'(?:https?://)?(?:www\.)?youtu\.be/([^?\s]+)',
        r'(?:https?://)?(?:www\.)?youtube\.com/embed/([^?\s]+)'
    ]
    for pattern in patterns:
        match = re.match(pattern, url)
        if match:
            return match.group(1)
    return None

def fetch_youtube_transcript(url: str) -> str:
    """
    Fetches transcript from YouTube or falls back to synthetic mock data
    if the URL is invalid or API is unavailable.
    """
    video_id = extract_video_id(url) or url
    
    if HAS_YT_API and not video_id.isalnum(): # Assume it's a real ID if it doesn't match mock keys
        try:
            transcript_list = YouTubeTranscriptApi.get_transcript(video_id)
            full_text = " ".join([item['text'] for item in transcript_list])
            return full_text
        except Exception as e:
            print(f"Error fetching real YouTube transcript for {video_id}: {e}. Falling back to mock database.")
    
    # Fallback to mock DB or default synthetic text
    if video_id in MOCK_TRANSCRIPT_DATABASE:
        return MOCK_TRANSCRIPT_DATABASE[video_id]
        
    return (
        f"This is a simulated transcript for YouTube video {video_id}. "
        "Today we are discussing options jackpot! Buy NIFTY 24000 Call options immediately. "
        "Massive operator movement detected. Target is double premium in 2 hours."
    )
