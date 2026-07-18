import os

def get_video_opts(format_id: str, save_dir: str = 'downloads') -> dict:
    os.makedirs(save_dir, exist_ok=True)
    format_str = f"{format_id}+bestaudio/best" if format_id else "bestvideo+bestaudio/best"
    return {
        'format': format_str,
        'outtmpl': os.path.join(save_dir, '%(title)s.%(ext)s'),
        'merge_output_format': 'mp4',
        'quiet': True,
        'no_warnings': True,
    }
