import yt_dlp
import pandas as pd

channel_url = input("Enter YouTube Channel URL: ").strip()

# Automatically open the Videos section
if channel_url.endswith("/"):
    channel_url = channel_url[:-1]

videos_url = channel_url + "/videos"

print("\nFetching videos...\n")

ydl_opts = {
    "extract_flat": True,
    "quiet": True,
    "skip_download": True,
    "ignoreerrors": True,
}

videos = []

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    info = ydl.extract_info(videos_url, download=False)

    if not info:
        print("Could not fetch channel.")
        exit()

    for video in info.get("entries", []):
        if not video:
            continue

        video_id = video.get("id")
        title = video.get("title")

        if video_id and title:
            videos.append({
                "Title": title,
                "Video URL": f"https://www.youtube.com/watch?v={video_id}"
            })

# Remove duplicates
videos = list({
    video["Video URL"]: video
    for video in videos
}.values())

df = pd.DataFrame(videos)

df.to_excel("youtube_videos.xlsx", index=False)

print(f"Done! {len(videos)} videos found.")
print("Saved as: youtube_videos.xlsx")