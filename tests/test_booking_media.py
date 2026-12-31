"""FBB-13: late frames never change a confirmation and a refused camera stops nothing."""

import json
import struct
from concurrent.futures import ThreadPoolExecutor
from itertools import permutations

import pytest

from streamware.booking_media import MAX_PHOTO_BYTES, WITHOUT_CAMERA, Frame, VideoIntake, describe_photo


def intake():
    return VideoIntake("DEMO-1", ("shelf", "door", "drawer"), category="crafts")


def live():
    video = intake()
    video.camera(True)
    return video


def png(width=800, height=600):
    return b"\x89PNG\r\n\x1a\n" + struct.pack(">I4sII", 13, b"IHDR", width, height) + b"\x08\x02\x00\x00\x00" + b"\0" * 4


def jpeg(width=800, height=600, exif=b"Exif\0\0GPS 54.35 18.64"):
    app1 = b"\xff\xe1" + struct.pack(">H", len(exif) + 2) + exif
    return b"\xff\xd8" + app1 + b"\xff\xff\xc2" + struct.pack(">HBHHB", 11, 8, height, width, 1) + b"\0" * 3 + b"\xff\xd9"


def test_suggestion_is_not_a_choice():
    video = live()
    assert video.suggest(video.frame(), "door")
    state = video.state()
    assert (state["suggestion"], state["choice"], state["confirmed"]) == ("door", None, False)
    with pytest.raises(ValueError):
        video.confirm(state["revision"])


def test_stale_frames_never_change_the_confirmation():
    video = live()
    early = [video.frame() for _ in range(3)]
    revision = video.choose("shelf")
    after_choice = video.frame()
    assert not any(video.suggest(frame, "door") for frame in early)
    confirmed = video.confirm(revision)
    assert (confirmed["choice"], confirmed["confirmed"]) == ("shelf", True)
    assert not any(video.suggest(frame, "drawer") for frame in [*early, after_choice])
    assert video.frame() is None
    assert video.state() == confirmed == video.confirm(revision)


def test_older_results_do_not_replace_newer_ones():
    for order in permutations(range(3)):
        video = live()
        frames = [video.frame() for _ in range(3)]
        for index in order:
            video.suggest(frames[index], video.options[index])
        assert video.state()["suggestion"] == "drawer", order


def test_frames_of_an_earlier_camera_session_are_dropped():
    video = live()
    old = video.frame()
    video.stop_camera()
    assert not video.suggest(old, "door")
    video.camera(True)
    assert not video.suggest(old, "door")
    assert not video.suggest(Frame(old.epoch + 2, 99, 0), "door"), "a frame that was never sent"
    assert video.suggest(video.frame(), "door")


def test_confirmation_must_match_what_was_shown():
    video = live()
    first = video.choose("shelf")
    second = video.choose("door")
    with pytest.raises(ValueError):
        video.confirm(first)
    video.confirm(second)
    with pytest.raises(ValueError):
        video.choose("shelf")
    video.change()
    assert video.state()["choice"] is None
    with pytest.raises(ValueError):
        video.confirm(second)


@pytest.mark.parametrize("answer", [False, None, "yes"])
def test_refused_camera_leaves_the_whole_path_open(answer):
    video = intake()
    video.camera(answer)
    state = video.state()
    assert (state["camera"], state["message"]) == ("REFUSED", WITHOUT_CAMERA)
    assert video.frame() is None
    assert video.confirm(video.choose("door"))["choice"] == "door"


def test_camera_failure_after_the_choice_keeps_it():
    video = live()
    confirmed = video.confirm(video.choose("door"))
    video.stop_camera()
    assert video.state() == {**confirmed, "camera": "STOPPED", "message": WITHOUT_CAMERA}


def test_parallel_analyses_do_not_touch_the_confirmation():
    for _ in range(20):
        video = live()
        frames = [video.frame() for _ in range(200)]
        with ThreadPoolExecutor(8) as pool:
            jobs = [pool.submit(video.suggest, frame, "drawer") for frame in frames]
            confirmed = video.confirm(video.choose("shelf"))
            [job.result() for job in jobs]
        assert video.state() == confirmed
        assert (confirmed["choice"], confirmed["suggestion"]) == ("shelf", None)


@pytest.mark.parametrize("data,kind", [(png(), "image/png"), (jpeg(), "image/jpeg")])
def test_photo_gives_pixels_and_a_question(data, kind):
    result = describe_photo(data, category="crafts", consent=True)
    assert (result["image_type"], result["pixels"]) == (kind, [800, 600])
    assert result["questions"] == ["DIMENSIONS_MISSING"]
    assert result["share_with_provider"] is False
    assert "GPS" not in json.dumps(result) and "54.35" not in json.dumps(result)


@pytest.mark.parametrize("data", [
    b"", b"GIF89a", png()[:20], png(0), png(60_000, 60_000), jpeg(0), jpeg()[:20], jpeg()[:-9], b"\xff\xd8\xff\xda\0\2",
    b"\xff\xd8\xff\xe1\0\0" * 3, b"\xff\xd8" + b"\xff" * 50, png() + b"\0" * MAX_PHOTO_BYTES,
])
def test_bad_photos_are_refused(data):
    with pytest.raises(ValueError):
        describe_photo(data, category="crafts", consent=True)


def test_consent_and_category():
    for consent in (False, None, "yes"):
        with pytest.raises(PermissionError):
            describe_photo(png(), category="crafts", consent=consent)
    for category in ("health", "unsupported", ""):
        with pytest.raises(ValueError):
            describe_photo(png(), category=category, consent=True)
        with pytest.raises(ValueError):
            VideoIntake("DEMO-1", ("a",), category=category)


def test_invalid_options():
    for options in ((), ("a", "a"), ("",)):
        with pytest.raises(ValueError):
            VideoIntake("DEMO-1", options, category="crafts")
    video = live()
    with pytest.raises(ValueError):
        video.choose("other")
    with pytest.raises(ValueError):
        video.suggest(video.frame(), "other")
