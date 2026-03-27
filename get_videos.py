"""
Part 1: Fetch Latest Videos from YouTube Channels
This script gets the most recent video from each of your favorite channels.
Filters out YouTube Shorts by checking the /shorts/ URL.
"""

import os
import requests
from googleapiclient.discovery import build
from dotenv import load_dotenv

# Load your secret API key from the .env file
load_dotenv()
YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")

# ========================================
# YOUR FAVORITE CHANNELS GO HERE
# Use the @ handle from the channel's YouTube page (most reliable)
# Example: youtube.com/@MrBeast → use "@MrBeast"
# ========================================
CHANNELS = [
    "@LatentSpacePod",
    "@ycombinator",
    "@a16z",
    "@RedpointAI",
    "@EveryInc",
    "@DataDrivenNYC",
    "@NoPriorsPodcast",
    "@DwarkeshPatel",
]


def get_channel_info(youtube, channel_handle):
    """
    Given a channel handle (@username), find its channel ID and uploads playlist ID.
    The uploads playlist contains ALL videos in exact upload order (most reliable).
    """
    handle = channel_handle.lstrip("@")

    request = youtube.channels().list(
        part="snippet,contentDetails",
        forHandle=handle
    )
    response = request.execute()

    if response.get("items"):
        channel = response["items"][0]
        return {
            "channel_id": channel["id"],
            "channel_name": channel["snippet"]["title"],
            "uploads_playlist_id": channel["contentDetails"]["relatedPlaylists"]["uploads"]
        }

    return None


def is_youtube_short(video_id):
    """
    Check if a video is a YouTube Short by testing the /shorts/ URL.
    """
    shorts_url = f"https://www.youtube.com/shorts/{video_id}"

    try:
        response = requests.head(shorts_url, allow_redirects=True, timeout=5)
        final_url = response.url
        return "/shorts/" in final_url
    except:
        return False


def get_latest_video(youtube, uploads_playlist_id, channel_name):
    """
    Get the most recent LONG-FORM video from a channel's uploads playlist.
    Skips YouTube Shorts by checking the /shorts/ URL pattern.
    """
    request = youtube.playlistItems().list(
        part="snippet",
        playlistId=uploads_playlist_id,
        maxResults=15
    )
    response = request.execute()

    for item in response.get("items", []):
        video_id = item["snippet"]["resourceId"]["videoId"]

        if is_youtube_short(video_id):
            continue

        return {
            "title": item["snippet"]["title"],
            "video_id": video_id,
            "description": item["snippet"]["description"],
            "channel": channel_name,
            "url": f"https://www.youtube.com/watch?v={video_id}"
        }

    return None


def main():
    """
    Main function - fetch latest long-form videos from all configured channels.
    """
    youtube = build("youtube", "v3", developerKey=YOUTUBE_API_KEY)

    print("Fetching latest LONG-FORM videos (skipping Shorts)...\n")
    print("=" * 60)

    videos = []

    for channel_handle in CHANNELS:
        print(f"Looking up: {channel_handle}")

        channel_info = get_channel_info(youtube, channel_handle)

        if channel_info:
            print(f"  Channel: {channel_info['channel_name']}")

            video = get_latest_video(
                youtube,
                channel_info["uploads_playlist_id"],
                channel_info["channel_name"]
            )

            if video:
                videos.append(video)
                print(f"  ✓ Found: {video['title']}")
                print(f"    URL: {video['url']}\n")
            else:
                print(f"  ✗ No long-form videos found\n")
        else:
            print(f"  ✗ Channel not found\n")

    print("=" * 60)
    print(f"Found {len(videos)} videos total!")

    return videos


if __name__ == "__main__":
    main()
