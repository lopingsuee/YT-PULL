import yt_dlp
from utils.progress import YtdlpRichProgress

def download_media(url: str, opts: dict, rich_progress: YtdlpRichProgress) -> bool:
    opts['progress_hooks'] = [rich_progress.hook]
    try:
        with yt_dlp.YoutubeDL(opts) as ydl:
            ydl.download([url])
        return True
    except Exception:
        return False
