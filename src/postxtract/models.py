from dataclasses import dataclass, field
from typing import Optional


@dataclass(slots=True)
class MediaItem:
    kind: str
    url: str
    local_path: Optional[str] = None
    alt_text: Optional[str] = None


@dataclass(slots=True)
class PostData:
    platform: str
    original_url: str
    post_id: Optional[str] = None

    author_display_name: Optional[str] = None
    author_handle: Optional[str] = None
    author_avatar_url: Optional[str] = None

    post_text: str = ""
    created_at: Optional[str] = None

    reply_count: Optional[int] = None
    repost_count: Optional[int] = None
    like_count: Optional[int] = None
    view_count: Optional[int] = None

    media: list[MediaItem] = field(default_factory=list)