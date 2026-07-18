# YT PULL

A professional, high-speed YouTube Video and Audio Downloader built with Python, `yt-dlp`, and `Rich`.

YT PULL offers a clean, minimalistic Command Line Interface (CLI) that guides you through downloading media without bloated menus. It features a seamless download process, a beautiful gradient terminal banner, and real-time progress bars.

## Features

- **Video & Audio Support**: Download MP4 video or MP3 audio seamlessly.
- **Resolution Selection**: Shows available resolutions with estimated file sizes in MB.
- **Zero Confirmation Flow**: Downloads start instantly upon resolution selection.
- **Beautiful CLI UI**: Minimalist design with Unicode icons, colors, and smooth `Rich` progress bars.
- **Modular Architecture**: Built with scalable `services/` and `cli/` modules, making it easy to extend for future GUI implementations.

## Prerequisites

1. **Python 3.10+**
2. **FFmpeg**: Required by `yt-dlp` to merge video and audio streams seamlessly.
   - *Windows*: Download from the official site or use `winget install ffmpeg`.
   - *Linux (Ubuntu/Debian)*: `sudo apt install ffmpeg`
   - *Mac (Homebrew)*: `brew install ffmpeg`

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/lopingsuee/yt-pull.git
   cd yt-pull
   ```

2. (Optional but recommended) Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   ```

3. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the main application from your terminal:

```bash
python main.py
```

### Flow Example

1. **Select Media Type**: Choose `[1]` for Video or `[2]` for Audio.
2. **Paste YouTube URL**: Provide the link to your desired video.
3. **Select Quality** *(Video only)*: The app fetches available formats. Choose your preferred resolution (e.g., `1080p - 25.40 MB`).
4. **Automatic Download**: YT PULL will instantly download the media into the `./downloads` folder with a smooth progress bar.

## Project Structure

```text
├── cli/                 # UI components and interactive menus
│   ├── banner.py
│   └── menu.py
├── services/            # Core business logic
│   ├── audio.py
│   ├── downloader.py
│   ├── metadata.py
│   └── video.py
├── utils/               # Utilities (validators, formatters, progress)
│   ├── formatter.py
│   ├── progress.py
│   └── validator.py
├── main.py              # Application entry point
├── requirements.txt     # Python dependencies
└── README.md            # This documentation
```
# YT-PULL
