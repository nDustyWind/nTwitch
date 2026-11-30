"""Converting stopped recordings to mp4, and not losing that work when the app quits."""
import sys
import time

import pytest
from rich.console import Console

from ntwitch import cli, tools
from ntwitch import recording_manager as rm

# Stands in for ffmpeg: writes a partial output file, waits, then writes the full copy.
FAKE_FFMPEG = (
    "import shutil, sys, time\n"
    "delay, src, dst = float(sys.argv[1]), sys.argv[2], sys.argv[3]\n"
    "open(dst, 'wb').write(b'partial')\n"
    "time.sleep(delay)\n"
    "shutil.copyfile(src, dst)\n"
)
RECORDING = b"\x47" + bytes(187)  # one MPEG-TS packet


@pytest.fixture
def fake_ffmpeg(monkeypatch):
    settings = {"delay": 0.3}
    monkeypatch.setattr(tools, "find_ffmpeg", lambda: sys.executable)
    monkeypatch.setattr(rm, "remux_command", lambda ffmpeg, source, destination: [
        sys.executable, "-c", FAKE_FFMPEG, str(settings["delay"]), str(source), str(destination)])
    yield settings
    rm.abort_conversions()  # never leave a conversion running into the next test


def stop_a_recording(tmp_path):
    ts = tmp_path / "xqc_20261130_120000.ts"
    ts.write_bytes(RECORDING * 100)
    mp4 = rm.RecordingManager(recording_path=str(tmp_path))._finalize(ts)
    return ts, mp4


def wait_until(condition, seconds=10.0):
    deadline = time.monotonic() + seconds
    while not condition():
        assert time.monotonic() < deadline, "timed out"
        time.sleep(0.05)


def test_stopped_recording_becomes_an_mp4(tmp_path, fake_ffmpeg):
    ts, mp4 = stop_a_recording(tmp_path)
    assert mp4 == ts.with_suffix(".mp4")
    assert rm.pending_conversions() == 1
    assert rm.wait_for_conversions(timeout=30)
    assert mp4.read_bytes() == RECORDING * 100
    assert not ts.exists() and not mp4.with_suffix(".mp4.part").exists()


def test_quitting_waits_for_running_conversions(tmp_path, fake_ffmpeg, monkeypatch):
    monkeypatch.setattr(cli.signal, "signal", lambda *args: None)  # leave pytest's Ctrl+C handling alone
    fake_ffmpeg["delay"] = 1.0
    ts, mp4 = stop_a_recording(tmp_path)
    cli.finish_recordings(Console(quiet=True))
    assert rm.pending_conversions() == 0
    assert mp4.exists() and not ts.exists() and not mp4.with_suffix(".mp4.part").exists()


def test_skipping_the_wait_keeps_the_ts_and_leaves_no_partial_file(tmp_path, fake_ffmpeg):
    fake_ffmpeg["delay"] = 60
    ts, mp4 = stop_a_recording(tmp_path)
    part = mp4.with_suffix(".mp4.part")
    wait_until(part.exists)  # the conversion is under way

    started = time.monotonic()
    rm.abort_conversions()
    assert time.monotonic() - started < 10, "skipping must not wait for ffmpeg to finish"
    assert rm.pending_conversions() == 0
    assert ts.read_bytes() == RECORDING * 100
    assert not mp4.exists() and not part.exists()


def test_nothing_to_wait_for_without_ffmpeg(tmp_path, monkeypatch):
    monkeypatch.setattr(tools, "find_ffmpeg", lambda: None)
    ts, kept = stop_a_recording(tmp_path)
    assert kept == ts and ts.exists()
    assert rm.pending_conversions() == 0
