import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

import square_filling as sf

SCRIPT = Path(sf.__file__)
# GIF tests may be skipped on a developer machine, but never on CI
NO_IMAGEMAGICK = not (shutil.which("magick") or shutil.which("convert"))


def run_cli(cwd, *args):
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        cwd=cwd,
        env={**os.environ, "MPLBACKEND": "Agg"},
        capture_output=True,
        text=True,
        check=True,
    ).stdout


@pytest.mark.parametrize("radius", [0.5, 1.0, 3.0])
def test_squares_touch_the_circle(radius):
    res = sf.main(n=5, radius=radius)
    for level, squares in res.items():
        assert len(squares) == 2**level
        for x1, y1, x2, y2 in squares:
            assert x2 - x1 == pytest.approx(y2 - y1)
            assert (x2 - radius) ** 2 + (y2 - radius) ** 2 == pytest.approx(radius**2)


def test_filter_removes_small_squares():
    radius, tolerance = 2.0, 0.05
    full = sf.main(n=8, radius=radius)
    filtered = sf.main(n=8, radius=radius, filter=tolerance)
    assert sum(map(len, filtered.values())) < sum(map(len, full.values()))
    for level, squares in filtered.items():
        if level == 0:
            continue
        for x1, y1, x2, y2 in squares:
            assert (x1 - x2) ** 2 + (y1 - y2) ** 2 > (radius * tolerance) ** 2


def test_csv_output(tmp_path):
    lines = run_cli(tmp_path, "-n", "3", "--csv").splitlines()
    assert lines[0] == "level,x1,y1,x2,y2"
    assert len(lines) == 1 + 1 + 2 + 4


def test_symmetry_uses_the_radius(tmp_path):
    out = run_cli(tmp_path, "-n", "1", "-r", "2", "--symmetry", "--csv")
    squares = [[float(v) for v in line.split(",")[1:]] for line in out.splitlines()[1:]]
    # One square in each corner of the [0, 4] x [0, 4] domain
    assert [square[:2] for square in squares] == [[0, 0], [4, 0], [4, 4], [0, 4]]


@pytest.mark.parametrize("options", [[], ["--symmetry", "--colormap", "jet"]])
def test_png_output(tmp_path, options):
    run_cli(tmp_path, "-n", "3", "-o", "res.png", *options)
    assert (tmp_path / "res.png").read_bytes().startswith(b"\x89PNG")


@pytest.mark.skipif(NO_IMAGEMAGICK and not os.environ.get("CI"), reason="ImageMagick is not installed")
def test_gif_output(tmp_path):
    run_cli(tmp_path, "-n", "2", "-o", "my squares.gif")
    assert (tmp_path / "my squares.gif").read_bytes().startswith(b"GIF8")
