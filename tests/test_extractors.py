from postxtract.extractors.x import XExtractor


def test_x_extractor_can_handle_x_url():
    assert XExtractor.can_handle("https://x.com/user/status/123") is True


def test_x_extractor_can_handle_twitter_url():
    assert XExtractor.can_handle("https://twitter.com/user/status/123") is True


def test_x_extractor_rejects_other_platforms():
    assert XExtractor.can_handle("https://bsky.app/profile/example.com/post/abc123") is False


def test_x_extractor_extracts_basic_post_data():
    extractor = XExtractor()
    post = extractor.extract("https://x.com/user/status/123")

    assert post.platform == "x"
    assert post.original_url == "https://x.com/user/status/123"
    assert post.post_id == "123"
    assert post.author_handle == "user"
    assert post.post_text == "Placeholder extracted text from X post."
    assert post.media == []