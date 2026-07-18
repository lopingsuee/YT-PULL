from rich.console import Console

BANNER_LINES = [
    r"██╗   ██╗████████╗      ██████╗ ██╗   ██╗██╗     ██╗",
    r"╚██╗ ██╔╝╚══██╔══╝      ██╔══██╗██║   ██║██║     ██║",
    r" ╚████╔╝    ██║         ██████╔╝██║   ██║██║     ██║",
    r"  ╚██╔╝     ██║         ██╔═══╝ ██║   ██║██║     ██║",
    r"   ██║      ██║         ██║     ╚██████╔╝███████╗███████╗",
    r"   ╚═╝      ╚═╝         ╚═╝      ╚═════╝ ╚══════╝╚══════╝",
]

COLORS = [
    "#8B0000",
    "#B22222",
    "#DC143C",
    "#FF0000",
    "#FF6B6B",
    "#FFFFFF"
]

def print_banner(console: Console):
    console.print()
    for color, line in zip(COLORS, BANNER_LINES):
        console.print(f"[{color}]{line}[/{color}]")
    
    console.print("\n[white]====================================================================[/white]")
    console.print("[bold white]                      Fast • Simple • Reliable[/bold white]")
    console.print("[bold white]                High-Speed YouTube Video Downloader[/bold white]")
    console.print("[white]====================================================================[/white]\n")
    console.print("[white]Version : 1.0.0[/white]")
    console.print("[white]Powered : Python • yt-dlp • FFmpeg[/white]")
    console.print("[white]Made BY : github.com/lopingsuee[/white]\n")
