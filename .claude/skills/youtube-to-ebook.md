# youtube-to-ebook skill

You are helping the user operate the **YouTube to Ebook** pipeline — a tool that fetches the latest videos from configured YouTube channels, extracts transcripts, rewrites them as magazine-quality articles using Claude AI, and delivers them as an EPUB ebook via email.

## Project Structure

```
.
├── main.py              # Full pipeline orchestrator
├── get_videos.py        # Fetch latest videos from YouTube channels (edit CHANNELS list here)
├── get_transcripts.py   # Extract transcripts via Supadata API
├── write_articles.py    # Generate articles with Claude AI
├── send_email.py        # Build EPUB + send email newsletter
├── video_tracker.py     # Track processed videos (avoid duplicates)
├── dashboard.py         # Streamlit web dashboard
├── .env                 # API keys (not committed)
├── .env.example         # Template for .env
└── requirements.txt     # Python dependencies
```

## Required API Keys (.env)

| Variable | Purpose | Where to get |
|----------|---------|--------------|
| `YOUTUBE_API_KEY` | Fetch channel videos | Google Cloud Console → APIs & Services → Credentials |
| `ANTHROPIC_API_KEY` | Generate articles with Claude | console.anthropic.com |
| `SUPADATA_API_KEY` | Extract transcripts | supadata.ai |
| `GMAIL_ADDRESS` | Send email (optional) | Your Gmail address |
| `GMAIL_APP_PASSWORD` | Gmail authentication (optional) | Google Account → Security → App Passwords |

## Common Tasks

When the user asks to **set up the project**:
1. Check if `.env` exists: `ls .env`
2. If not, copy from template: `cp .env.example .env`
3. Open `.env` and prompt user to fill in each API key
4. Install dependencies: `pip install -r requirements.txt`

When the user asks to **add or remove channels**:
- Edit the `CHANNELS` list in `get_videos.py`
- Use `@handle` format (e.g. `"@MrBeast"`)
- You can also parse YouTube URLs to extract the handle

When the user asks to **run the pipeline**:
```bash
python main.py
```
This runs all 5 steps: fetch → filter duplicates → transcribe → write → email.

When the user asks to **run individual steps**:
```bash
python get_videos.py        # Test video fetching
python get_transcripts.py   # Test transcript extraction
python write_articles.py    # Test article generation
python send_email.py        # Test email sending
python video_tracker.py     # View processed video history
```

When the user asks to **launch the dashboard**:
```bash
python -m streamlit run dashboard.py
```

When the user wants to **reset processed video history** (re-process all videos):
```bash
rm processed_videos.json
```
Or use `video_tracker.py` to inspect what's been processed.

When the user asks to **schedule automatic runs** (macOS):
- The repo includes a `com.youtube.newsletter.plist` for launchctl
- Configure it to run `python main.py` weekly

## Pipeline Flow

```
get_videos.py      →  List of {title, video_id, channel, url, description}
        ↓
video_tracker.py   →  Filter already-processed videos
        ↓
get_transcripts.py →  Add transcript text to each video dict
        ↓
write_articles.py  →  Generate markdown articles using Claude
        ↓
send_email.py      →  Build EPUB + send HTML email with attachment
        ↓
video_tracker.py   →  Mark videos as processed
```

## Troubleshooting

- **No videos found**: Check `YOUTUBE_API_KEY` is valid and channels in `CHANNELS` list use `@handle` format
- **No transcripts**: Check `SUPADATA_API_KEY`; some videos don't have transcripts available
- **Article generation fails**: Check `ANTHROPIC_API_KEY` and account credits
- **Email not sending**: Ensure `GMAIL_APP_PASSWORD` is an App Password (not your regular Gmail password); enable 2FA first
- **All videos skipped**: Delete `processed_videos.json` to reprocess

Now help the user with their specific request. Read the relevant source files as needed before suggesting changes.
