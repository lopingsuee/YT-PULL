import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from rich.console import Console
from cli.banner import print_banner
from cli.menu import print_success, print_error, print_info, prompt_input, prompt_media_type, prompt_quality
from utils.validator import is_youtube_url
from utils.formatter import format_time
from utils.progress import YtdlpRichProgress
from services.metadata import extract_metadata
from services.audio import get_audio_opts
from services.video import get_video_opts
from services.downloader import download_media

console = Console()

def main():
    print_banner(console)
    
    media_type = prompt_media_type()
    console.print()
    
    url = prompt_input("Paste YouTube URL")
    if not is_youtube_url(url):
        console.print()
        print_error("Invalid YouTube URL.\n")
        return
        
    console.print()
    print_info("Fetching video information...\n")
    
    video_info = extract_metadata(url)
    if not video_info:
        print_error("Failed to fetch metadata.\n")
        return
        
    console.print(f"[white]Title    : {video_info['title']}[/white]")
    console.print(f"[white]Duration : {format_time(video_info['duration'])}[/white]")
    console.print(f"[white]Channel  : {video_info['channel']}[/white]\n")
    
    selected_format = None
    if media_type == 'video':
        if not video_info['formats']:
            print_error("Video unavailable in suitable formats.\n")
            return
        selected_format = prompt_quality(video_info['formats'])
        console.print()
        
    save_dir = "downloads"
    console.print("[white]Save to[/white]\n")
    console.print(f"[white]./{save_dir}[/white]\n")
    
    console.print("[white]Ready to download[/white]\n")
    console.print("[white]Media[/white]")
    console.print(f"[white]{media_type.capitalize()}[/white]\n")
    
    if media_type == 'video' and selected_format:
        console.print("[white]Quality[/white]")
        console.print(f"[white]{selected_format['label']}[/white]\n")
        
    console.print("[white]Output[/white]")
    console.print(f"[white]{save_dir}/[/white]\n")
    
    if media_type == 'audio':
        opts = get_audio_opts(save_dir)
    else:
        opts = get_video_opts(selected_format['format_id'], save_dir)
        
    rich_progress = YtdlpRichProgress()
    
    console.print("[white]Downloading...[/white]\n")
    with rich_progress.progress:
        success = download_media(url, opts, rich_progress)
        
    console.print()
    if success:
        print_success("Download completed.\n")
        console.print("[white]Saved to[/white]\n")
        console.print(f"[white]{save_dir}/[/white]\n")
    else:
        print_error("Download failed.\n")

if __name__ == "__main__":
    main()
