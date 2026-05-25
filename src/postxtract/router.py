from urllib.parse import urlparse


SUPPORTED_PLATFORMS = {
    "x.com": "x",
    "www.x.com": "x",
    "twitter.com": "x",
    "www.twitter.com": "x",
    "bsky.app": "bluesky",
    "www.bsky.app": "bluesky",
    "truthsocial.com": "truthsocial",
    "www.truthsocial.com": "truthsocial",
}


def detect_platform(url: str) -> str:
    parsed = urlparse(url)
    hostname = (parsed.hostname or "").lower()

    if not hostname:
        raise ValueError("Could not detect a hostname from the URL.")

    platform = SUPPORTED_PLATFORMS.get(hostname)

    if platform is None:
        raise ValueError(f"Unsupported platform: {hostname}")

    return platform