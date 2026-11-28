"""Upload to YouTube with the YouTube Data API v3 (videos.insert, resumable)."""
from __future__ import annotations

import re
from pathlib import Path

from common import PlatformError, env, get_token, log, probe_video, truncate

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]
EDIT_SCOPE = "https://www.googleapis.com/auth/youtube.force-ssl"


def _service():
    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build

    refresh = get_token("youtube", "refresh_token", "YT_REFRESH_TOKEN")
    if not refresh:
        raise PlatformError("No YouTube refresh token. Run: python scripts/auth.py youtube")
    creds = Credentials(
        token=None,
        refresh_token=refresh,
        client_id=env("YT_CLIENT_ID", required=True),
        client_secret=env("YT_CLIENT_SECRET", required=True),
        token_uri="https://oauth2.googleapis.com/token",
        scopes=None,  # use whatever the saved sign-in allows (upload, or upload + edit)
    )
    return build("youtube", "v3", credentials=creds, cache_discovery=False)


MAX_HASHTAGS = 15  # YouTube ignores every hashtag on a video that has more than 15
_TAG = re.compile(r"(?<!\w)#\w+")


def _cap_hashtags(title: str, description: str, reserve: int = 0) -> str:
    """Drop description hashtags beyond YouTube's limit (title tags count first)."""
    budget = MAX_HASHTAGS - reserve - len(_TAG.findall(title))
    kept = 0

    def keep(m: re.Match) -> str:
        nonlocal kept
        kept += 1
        return m.group(0) if kept <= budget else ""

    out = _TAG.sub(keep, description)
    return re.sub(r"[ \t]{2,}", " ", out).strip()


def build_metadata(caption: str, video: Path, override: dict | None = None) -> dict:
    override = override or {}
    has_caption = bool(caption and caption.strip())
    # Title = the first line that has words, not just hashtags (some captions open with a hashtag line).
    story = [_TAG.sub("", ln).strip(" \t-|·") for ln in (caption or "").splitlines()]
    story = [ln for ln in story if re.search(r"[A-Za-z\u0600-\u06FF]{2,}", ln)]
    first_line = story[0] if (has_caption and story) else env("YT_FALLBACK_TITLE", "New video")
    title = override.get("title") or first_line
    description = override.get("description") or (caption if has_caption else env("YT_FALLBACK_DESCRIPTION", ""))
    info = probe_video(video)
    is_short = bool(info.get("duration") and info["duration"] <= 180 and
                    info.get("height", 0) >= info.get("width", 1))
    add_shorts = is_short and "#shorts" not in (title + description).lower()
    description = _cap_hashtags(title, description, reserve=1 if add_shorts else 0)
    if add_shorts:
        description = (description + "\n\n#Shorts").strip()
    return {
        "title": truncate(title.replace("<", "").replace(">", ""), 100),
        "description": truncate(description.replace("<", "").replace(">", ""), 5000),
        "privacy": override.get("privacy") or env("YT_PRIVACY", "public"),
        "category": env("YT_CATEGORY_ID", "22"),  # 22 = People & Blogs
        "is_short": is_short,
    }


def upload(video: Path, caption: str, override: dict | None = None) -> dict:
    from googleapiclient.errors import HttpError
    from googleapiclient.http import MediaFileUpload

    meta = build_metadata(caption, video, override)
    body = {
        "snippet": {"title": meta["title"], "description": meta["description"],
                    "categoryId": meta["category"]},
        "status": {"privacyStatus": meta["privacy"],
                   "selfDeclaredMadeForKids": env("YT_MADE_FOR_KIDS", "false").lower() == "true"},
    }
    media = MediaFileUpload(str(video), mimetype="video/*", chunksize=8 << 20, resumable=True)
    try:
        req = _service().videos().insert(part="snippet,status", body=body, media_body=media)
        resp = None
        while resp is None:
            status, resp = req.next_chunk()
            if status:
                log(f"  YouTube upload {int(status.progress() * 100)}%")
    except HttpError as e:
        raise PlatformError(f"YouTube upload failed: {e}") from e
    vid = resp["id"]
    return {"id": vid, "url": f"https://youtu.be/{vid}",
            "privacy": resp.get("status", {}).get("privacyStatus")}


def set_title(video_id: str, title: str) -> dict:
    """Rename an uploaded video (needs the sign-in that includes youtube.force-ssl)."""
    from googleapiclient.errors import HttpError

    svc = _service()
    try:
        items = svc.videos().list(part="snippet", id=video_id).execute().get("items", [])
        if not items:
            raise PlatformError(f"video {video_id} not found on this channel")
        snip = items[0]["snippet"]
        body = {"id": video_id, "snippet": {"title": truncate(title.replace("<", "").replace(">", ""), 100),
                                             "description": snip.get("description", ""),
                                             "categoryId": snip.get("categoryId", "22"),
                                             "tags": snip.get("tags", [])}}
        svc.videos().update(part="snippet", body=body).execute()
    except HttpError as e:
        raise PlatformError(f"YouTube rename failed: {e}") from e
    return {"id": video_id, "title": body["snippet"]["title"]}
