"""Rebuild the three schematic videos. Requires numpy and imageio-ffmpeg."""
from pathlib import Path
import subprocess
import math
import numpy as np
import imageio_ffmpeg

DEST = Path(__file__).resolve().parents[1] / "website/products/camel-curd-optics/examples"
Y, X = np.indices((360, 640))
def make(kind):
    label = f"MODELED  /  {kind.upper()}  /  V1"
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    command = [ff, "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
               "-s", "640x360", "-r", "20", "-i", "-", "-vf",
               f"drawtext=text='{label}':x=20:y=16:fontsize=18:fontcolor=white",
               "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", "-threads", "1",
               "-movflags", "+faststart", str(DEST / f"modeled-{kind}-v1.mp4")]
    with subprocess.Popen(command, stdin=subprocess.PIPE) as proc:
        for i in range(100):
            t = i / 20
            elapsed = max(t-.55, 0)
            wave = math.sin(9*elapsed)*math.exp(-elapsed*(1.1 if kind!="firm" else 2.8))
            shake = round(27*wave) if kind=="shake" else 0
            y = Y-shake
            frame = np.full((360,640,3), [32,57,53], dtype=np.uint8)
            frame[(X%40==0)|(y%40==0)] = [42,69,65]
            frame[(X>=54)&(X<100)&(y>=155)&(y<170)] = [245,214,143]
            cup = (X>=174)&(X<=527)&(y>=92)&(y<=296)
            frame[cup] = [120,157,148]
            inner = cup & (X>181)&(X<520)&(y<287)
            frame[inner] = [52,83,80]
            amp = 30 if kind=="weak" else 10 if kind=="firm" else 0
            boundary = 170+amp*wave*(X-350)/125
            frame[inner & (y>=boundary)] = [240,231,198]
            frame[(X>=156)&(X<=546)&(y>=300)&(y<=311)] = [209,141,75]
            # Independent timing witness changes even when the specimen is stationary.
            frame[323:331,20:22+i*5] = [165,194,182]
            proc.stdin.write(frame.tobytes())
        proc.stdin.close()
        if proc.wait():
            raise SystemExit("Fixture encoding failed")
if __name__ == "__main__":
    DEST.mkdir(parents=True, exist_ok=True)
    for name in ("weak", "firm", "shake"):
        make(name)

