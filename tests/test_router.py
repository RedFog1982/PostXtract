import pytest

from postxtract.router import detect_platform


def test_detect_x_platform():
    assert detect_platform("https://x.com/user/status/123") == "x"


def test_detect_twitter_platform():
    assert detect_platform("https://twitter.com/user/status/123") == "x"


def test_detect_bluesky_platform():
    assert detect_platform("https://bsky.app/profile/example.com/post/abc123") == "bluesky"


def test_detect_truthsocial_platform():
    assert detect_platform("https://truthsocial.com/@user/posts/123456") == "truthsocial"


def test_unsupported_platform_raises_error():
    with pytest.raises(ValueError):
        detect_platform("https://example.com/post/123")


def test_missing_hostname_raises_error():
    with pytest.raises(ValueError):
        detect_platform("not-a-valid-url")