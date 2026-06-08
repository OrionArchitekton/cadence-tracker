"""Tests for the content-hash dedup cell."""

from cadence.hash import content_hash


def test_identical_content_hashes_match() -> None:
    assert content_hash("Hello world") == content_hash("Hello world")


def test_whitespace_normalization_collides() -> None:
    assert content_hash("Hello   world") == content_hash("hello world")


def test_distinct_content_hashes_differ() -> None:
    assert content_hash("Hello") != content_hash("Goodbye")


def test_hash_is_stable_hex() -> None:
    h = content_hash("anything")
    assert len(h) == 64
    int(h, 16)  # raises if not hex
