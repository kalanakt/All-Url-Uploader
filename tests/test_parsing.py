from aiogram.types import MessageEntity

from services.parsing import is_probable_youtube_url, parse_user_input


def test_parse_pipe_filename():
    parsed = parse_user_input("https://example.com/video.mp4|custom.mp4")

    assert parsed.source_url == "https://example.com/video.mp4"
    assert parsed.custom_file_name == "custom.mp4"


def test_parse_pipe_auth():
    parsed = parse_user_input("https://example.com/file|name|user|pass")

    assert parsed.username == "user"
    assert parsed.password == "pass"


def test_parse_star_filename():
    parsed = parse_user_input("https://example.com/video.mp4 * renamed.mp4")

    assert parsed.custom_file_name == "renamed.mp4"


def test_detect_youtube_url():
    assert is_probable_youtube_url("https://youtu.be/test")
    assert is_probable_youtube_url("https://www.youtube.com/watch?v=test")


def test_url_entity_offsets_use_utf16_units():
    # The emoji is 2 UTF-16 code units but 1 Python character, so slicing the
    # text with the raw offset would cut the URL short.
    text = "\U0001F600 https://example.com/video.mp4"
    entity = MessageEntity(type="url", offset=3, length=len("https://example.com/video.mp4"))

    parsed = parse_user_input(text, [entity])

    assert parsed.source_url == "https://example.com/video.mp4"
