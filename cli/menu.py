from rich.console import Console

console = Console()

def print_success(message: str):
    console.print(f"[green]✓[/green] [white]{message}[/white]")

def print_error(message: str):
    console.print(f"[red]✗[/red] [white]{message}[/white]")

def print_info(message: str):
    console.print(f"[white]ℹ[/white] [white]{message}[/white]")

def print_warning(message: str):
    console.print(f"[yellow]⚠[/yellow] [white]{message}[/white]")

def prompt_input(prompt_text: str = "") -> str:
    if prompt_text:
        console.print(f"[white]{prompt_text}[/white]\n")
    return console.input("[cyan]>[/cyan] ").strip()

def prompt_media_type() -> str:
    while True:
        console.print("[white]Select media type[/white]\n")
        console.print("[white][1] Video (MP4)[/white]")
        console.print("[white][2] Audio (MP3)[/white]\n")
        choice = prompt_input()
        if choice == '1':
            return 'video'
        elif choice == '2':
            return 'audio'
        else:
            console.print("\n[red]Invalid selection.[/red]")
            console.print("[red]Please enter 1 or 2.[/red]\n")

def prompt_quality(formats: list) -> dict:
    while True:
        console.print("\n[white]Available quality[/white]\n")
        for i, fmt in enumerate(formats, 1):
            console.print(f"[white][{i}] {fmt['label']}[/white]")
        console.print()
        
        choice = prompt_input()
        try:
            idx = int(choice) - 1
            if 0 <= idx < len(formats):
                return formats[idx]
        except ValueError:
            pass
        
        console.print(f"\n[red]Invalid selection.[/red]")
        console.print(f"[red]Please enter a number between 1 and {len(formats)}.[/red]\n")
