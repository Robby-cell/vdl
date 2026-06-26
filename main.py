import argparse
import sys
import yt_dlp

def main():
    # 1. Set up the command line arguments
    parser = argparse.ArgumentParser(
        description="Universal Video Downloader (Supports TikTok, YouTube, Instagram, X, etc.)",
        formatter_class=argparse.RawTextHelpFormatter
    )

    # The only required argument is the URL
    parser.add_argument("url", help="The URL of the video or playlist to download")

    # Optional arguments
    parser.add_argument("-f", "--format", default="bestvideo+bestaudio/best", 
                        help="Choose the format (e.g., 'best', 'mp4', 'bestvideo[ext=mp4]+bestaudio[ext=m4a]').\nDefault is best video + best audio.")
    parser.add_argument("-o", "--output", default="%(uploader)s_%(title)s.%(ext)s", 
                        help="Set the output filename template.\nDefault: 'Uploader_Title.ext'")
    parser.add_argument("-q", "--quiet", action="store_true", 
                        help="Enable quiet mode (hides the download progress and terminal text)")
    parser.add_argument("-x", "--audio-only", action="store_true", 
                        help="Extract audio only and convert to MP3")
    parser.add_argument("-F", "--list-formats", action="store_true", 
                        help="List all available formats/resolutions for the video without downloading")
    parser.add_argument("--playlist", action="store_true", 
                        help="Allow downloading full playlists (default is to download only the single video)")
    parser.add_argument("--subtitles", action="store_true", 
                        help="Download and embed subtitles (if available)")

    # Parse the arguments from the terminal
    args = parser.parse_args()

    # 2. Build the yt-dlp configuration dictionary based on user input
    ydl_opts = {
        'outtmpl': args.output,
        'quiet': args.quiet,
        'noplaylist': not args.playlist, # By default, prevent accidental massive playlist downloads
    }

    # If the user just wants to see available formats
    if args.list_formats:
        ydl_opts['listformats'] = True
    # If the user wants an MP3
    elif args.audio_only:
        ydl_opts['format'] = 'bestaudio/best'
        ydl_opts['postprocessors'] = [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }]
    # Standard video download
    else:
        ydl_opts['format'] = args.format

    # If the user wants subtitles
    if args.subtitles:
        ydl_opts['writesubtitles'] = True
        ydl_opts['subtitleslangs'] = ['en'] # Change 'en' to 'all' for all languages
        ydl_opts['postprocessors'] = ydl_opts.get('postprocessors', []) + [{
            'key': 'FFmpegEmbedSubtitle',
        }]

    # 3. Execute the download
    if not args.quiet and not args.list_formats:
        print(f"\n🚀 Preparing to download: {args.url}")

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([args.url])
        if not args.quiet and not args.list_formats:
            print("\n✅ Download completed successfully!")
    except Exception as e:
        print(f"\n❌ An error occurred: {e}", file=sys.stderr)

if __name__ == "__main__":
    main()
