"""Optional photo and video intake for Booking Bridge (FBB-13).

A picture can only suggest an option. The person chooses and confirms, and a result that
was computed from an older frame never changes that. Everything also works without a
camera. This module opens no camera, network or file and keeps no pixels: the caller
passes the answer of the browser and the results of its own local analysis.
"""

import threading
from dataclasses import dataclass
from typing import Any, Dict, Optional, Sequence, Tuple

SCHEMA = "streamware.booking-media/v1"
CATEGORIES = ("hairdressing", "crafts")
MAX_PHOTO_BYTES = 10 * 1024 * 1024
MAX_PIXELS = 50_000_000
WITHOUT_CAMERA = "Kamera nie jest potrzebna. Wybierz opcję poniżej albo opisz potrzebę przez SMS lub telefon."

_PNG = b"\x89PNG\r\n\x1a\n"
# JPEG start-of-frame markers; C4, C8 and CC have other meanings.
_SOF = frozenset(range(0xC0, 0xD0)) - {0xC4, 0xC8, 0xCC}


def _category(value: str) -> None:
    if value not in CATEGORIES:
        raise ValueError("photos and video are not accepted for this category")


def _size(data: bytes) -> Tuple[str, int, int]:
    """Type, width and height in pixels, read from the header alone."""
    if data[:8] == _PNG:
        if len(data) < 24 or data[12:16] != b"IHDR":
            raise ValueError("damaged image")
        return "image/png", int.from_bytes(data[16:20], "big"), int.from_bytes(data[20:24], "big")
    if data[:2] != b"\xff\xd8":
        raise ValueError("only JPEG and PNG photos are accepted")
    at = 2
    while at + 4 <= len(data) and data[at] == 0xFF:
        marker = data[at + 1]
        if marker == 0xFF:  # fill byte
            at += 1
            continue
        length = int.from_bytes(data[at + 2:at + 4], "big")
        if marker in _SOF:
            if length < 7 or at + 9 > len(data):
                break
            height, width = (int.from_bytes(data[i:i + 2], "big") for i in (at + 5, at + 7))
            return "image/jpeg", width, height
        if marker in (0xD9, 0xDA) or length < 2:
            break
        at += 2 + length
    raise ValueError("damaged image")


def describe_photo(data: bytes, *, category: str, consent: bool) -> Dict[str, Any]:
    """What a photo says for certain. Real dimensions are always a question.

    The result has no EXIF data such as a place or a device, and no part of the picture.
    """
    _category(category)
    if consent is not True:
        raise PermissionError("the person did not agree to use the photo")
    if not 0 < len(data) <= MAX_PHOTO_BYTES:
        raise ValueError("empty or too large photo")
    kind, width, height = _size(data)
    if not width or not height or width * height > MAX_PIXELS:
        raise ValueError("invalid image size")
    return {
        "schema": SCHEMA,
        "image_type": kind,
        "pixels": [width, height],
        "questions": ["DIMENSIONS_MISSING"],
        "share_with_provider": False,
    }


@dataclass(frozen=True)
class Frame:
    """Ticket of one frame. The analysis returns it together with its result."""

    epoch: int
    sequence: int
    revision: int


class VideoIntake:
    """One video conversation beside a list of options.

    `epoch` changes when the camera starts or stops and `revision` when the person acts. A
    suggestion is accepted only when both are current, so a late analysis is dropped. No
    method waits for an analysis.
    """

    def __init__(self, request_id: str, options: Sequence[str], *, category: str):
        _category(category)
        self.options = tuple(options)
        if not request_id or not all(self.options) or not 1 <= len(self.options) == len(set(self.options)):
            raise ValueError("a request needs an identifier and different options")
        self.request_id = request_id
        self._lock = threading.Lock()
        self._camera = "NOT_ASKED"
        self._epoch = self._sent = self._seen = self._revision = 0
        self._suggestion = None  # type: Optional[str]
        self._choice = None  # type: Optional[str]
        self._confirmed = False

    def camera(self, allowed: bool) -> None:
        """The answer of the browser. A refusal does not stop the conversation."""
        with self._lock:
            self._camera = "LIVE" if allowed is True else "REFUSED"
            self._new_epoch()

    def stop_camera(self) -> None:
        with self._lock:
            if self._camera == "LIVE":
                self._camera = "STOPPED"
                self._new_epoch()

    def _new_epoch(self) -> None:
        self._epoch += 1
        self._suggestion = None

    def frame(self) -> Optional[Frame]:
        """A ticket for the next frame, or None when no frame should be analysed."""
        with self._lock:
            if self._camera != "LIVE" or self._confirmed:
                return None
            self._sent += 1
            return Frame(self._epoch, self._sent, self._revision)

    def suggest(self, frame: Frame, option: str) -> bool:
        """Result of an analysis. False means that it came too late and changed nothing."""
        if option not in self.options:
            raise ValueError("unknown option")
        with self._lock:
            if (
                self._camera != "LIVE"
                or self._confirmed
                or (frame.epoch, frame.revision) != (self._epoch, self._revision)
                or not self._seen < frame.sequence <= self._sent
            ):
                return False
            self._seen = frame.sequence
            self._suggestion = option
            return True

    def choose(self, option: str) -> int:
        """A choice made by the person. Returns the revision that a confirmation needs."""
        if option not in self.options:
            raise ValueError("unknown option")
        with self._lock:
            if self._confirmed:
                raise ValueError("already confirmed, use change() first")
            self._choice, self._suggestion = option, None
            self._revision += 1
            return self._revision

    def confirm(self, revision: int) -> Dict[str, Any]:
        """Confirm the choice that was shown as `revision`. Repeating it is harmless."""
        with self._lock:
            if self._choice is None or revision != self._revision:
                raise ValueError("the confirmed choice is not the current one")
            self._confirmed, self._suggestion = True, None
            return self._state()

    def change(self) -> None:
        """The person withdraws the choice."""
        with self._lock:
            self._choice, self._suggestion, self._confirmed = None, None, False
            self._revision += 1

    def state(self) -> Dict[str, Any]:
        with self._lock:
            return self._state()

    def _state(self) -> Dict[str, Any]:
        return {
            "schema": SCHEMA,
            "request_id": self.request_id,
            "camera": self._camera,
            "message": WITHOUT_CAMERA if self._camera in ("REFUSED", "STOPPED") else None,
            "options": list(self.options),
            "suggestion": self._suggestion,
            "choice": self._choice,
            "revision": self._revision,
            "confirmed": self._confirmed,
            "authorises_execution": False,
        }
