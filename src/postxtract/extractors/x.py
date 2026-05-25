from urllib.parse import urlparse

from postxtract.extractors.base import BaseExtractor
from postxtract.models import PostData


class XExtractor(BaseExtractor):
    platform = "x"

    @classmethod
    def can_handle(cls, url: str) -> bool:
        hostname = (urlparse(url).hostname or "").lower()
        return hostname in {"x.com", "www.x.com", "twitter.com", "www.twitter.com"}

    def extract(self, url: str) -> PostData:
        path_parts = [part for part in urlparse(url).path.split("/") if part]

        post_id = None
        if "status" in path_parts:
            status_index = path_parts.index("status")
            if status_index + 1 < len(path_parts):
                post_id = path_parts[status_index + 1]

        return PostData(
            platform=self.platform,
            original_url=url,
            post_id=post_id,
            author_handle=path_parts[0] if path_parts else None,
            post_text="Placeholder extracted text from X post.",
        )