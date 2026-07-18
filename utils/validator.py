import re

def is_youtube_url(url: str) -> bool:
    """
    Validates if the given URL is a valid YouTube video or playlist URL.
    """
    pattern = r'^(https?://)?(www\.)?(youtube\.com|youtu\.be)/(watch\?v=|playlist\?list=|embed/|v/)?[a-zA-Z0-9_-]+.*'
    return bool(re.match(pattern, url))
