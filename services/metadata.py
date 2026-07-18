import yt_dlp
from typing import Optional, Dict, Any

def extract_metadata(url: str) -> Optional[Dict[str, Any]]:
    ydl_opts = {
        'quiet': True,
        'no_warnings': True,
        'extract_flat': False,
    }
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            
            formats = []
            for f in info.get('formats', []):
                if f.get('vcodec') != 'none':
                    res = f.get('resolution')
                    height = f.get('height')
                    if not res and height:
                        res = f"{height}p"
                    elif not res:
                        continue
                    
                    filesize = f.get('filesize') or f.get('filesize_approx')
                    size_str = f" - {filesize / 1024 / 1024:.2f} MB" if filesize else ""
                    
                    formats.append({
                        'format_id': f.get('format_id', ''),
                        'label': f"{res}{size_str}",
                        'ext': f.get('ext', 'mp4'),
                        'height': height or 0
                    })
            
            formats.sort(key=lambda x: x['height'] if isinstance(x['height'], int) else 0, reverse=True)
            
            unique_formats = []
            seen_labels = set()
            for f in formats:
                if f['label'] not in seen_labels and f['height'] > 0:
                    unique_formats.append(f)
                    seen_labels.add(f['label'])
            
            return {
                'title': info.get('title', 'Unknown Title'),
                'duration': info.get('duration', 0),
                'channel': info.get('uploader', 'Unknown Channel'),
                'formats': unique_formats
            }
    except Exception:
        return None
