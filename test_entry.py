import os
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent


def test_entry_png_spec():
    data = (HERE / "entry.png").read_bytes()
    assert data[:8] == b"\x89PNG\r\n\x1a\n"
    assert struct.unpack(">II", data[16:24]) == (1024, 1024)
    assert 0 < len(data) <= 1_048_576


def test_main_copies_to_output_dir():
    with tempfile.TemporaryDirectory() as tmp:
        env = {**os.environ, "MAKEFUN_OUTPUT_DIR": tmp}
        subprocess.run([sys.executable, str(HERE / "main.py")], check=True, env=env)
        out = Path(tmp) / "entry.png"
        assert out.read_bytes() == (HERE / "entry.png").read_bytes()


if __name__ == "__main__":
    test_entry_png_spec()
    test_main_copies_to_output_dir()
    print("ok")
