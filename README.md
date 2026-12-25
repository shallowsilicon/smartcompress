# smartcompress
Fast offline audio compressor that shrinks files by up to 75% without noticeable quality loss.
# Why I built This

I made this tool so I could add more than 8 songs on my feature phone with only 17.4 MB of free internal storage because the OS took the rest. 

I built smartcompress to run locally using Python and FFmpeg by stripping cover art.

## Benchmarks
| Track | Original Format & Size | Compressed (80k Mono) | Space Saved |
| :--- | :--- | :--- | :--- |
| Clarx - Zig Zag | MP3 · 320 kbps · 7.96 MB | 1.98 MB | 75.1% |
| ADML - Greatman Takit | M4A · 256 kbps · 5.21 MB | 1.62 MB | 68.9% |

## Requirements 

* Python 3 (standard library only; no pip install needed)
* FFmpeg installed and available in your system path (winget install Gyan.FFmpeg on Windows)

## Usage

1. Run the script:
   ```bash
   python smartcompress.py
   ```
2. Right-click on any audio or video file (yes, this is also a video-to-audio program that also compresses the audio for you).
3. In File Explorer, select **Copy as Path** and paste it into the terminal, then press **Enter**.
4. Your compressed file is saved right next to the original, and you would know by `_converted.mp3`. Type `exit` to quit.
