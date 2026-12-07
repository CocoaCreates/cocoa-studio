"""Join three anchored clips (logo->graphic, graphic hold, graphic->logo) into a 20 s seamless loop.
Usage: python3 build_loop.py a.mp4 b.mp4 c.mp4 out.mp4 [--size 1920x1080]
Needs ffmpeg, opencv-python, numpy. See skills/spec-board/references/logo-reveal-loop.md."""
import sys, subprocess, tempfile, os, cv2, numpy as np

def frame(path, last=False):
    cap = cv2.VideoCapture(path); n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    cap.set(cv2.CAP_PROP_POS_FRAMES, max(n - 2, 0) if last else 0); ok, f = cap.read(); return f

def affine(src, dst):
    s = cv2.SIFT_create(4000)
    g1, g2 = (cv2.cvtColor(x, cv2.COLOR_BGR2GRAY) for x in (src, dst))
    k1, d1 = s.detectAndCompute(g1, None); k2, d2 = s.detectAndCompute(g2, None)
    good = [a for a, b in cv2.BFMatcher().knnMatch(d1, d2, k=2) if a.distance < 0.7 * b.distance]
    p1 = np.float32([k1[m.queryIdx].pt for m in good]); p2 = np.float32([k2[m.trainIdx].pt for m in good])
    M, _ = cv2.estimateAffinePartial2D(p1, p2, method=cv2.RANSAC, ransacReprojThreshold=2); return M

def main():
    a, b, c, out = sys.argv[1:5]
    W, H = (1920, 1080)
    if '--size' in sys.argv: W, H = map(int, sys.argv[sys.argv.index('--size') + 1].split('x'))
    A_end, B0, B1, C0 = frame(a, True), frame(b), frame(b, True), frame(c)
    M0, M1 = affine(B0, A_end), affine(B1, C0)
    print('middle clip offset vs A end: dx %.1f dy %.1f; vs C start: dx %.1f dy %.1f' % (M0[0, 2], M0[1, 2], M1[0, 2], M1[1, 2]))
    tmp = tempfile.mkdtemp(); bal = os.path.join(tmp, 'b_aligned.mp4')
    cap = cv2.VideoCapture(b); frames = []
    while True:
        ok, f = cap.read()
        if not ok: break
        frames.append(cv2.resize(f, (W, H)))
    A_end, C0 = cv2.resize(A_end, (W, H)), cv2.resize(C0, (W, H))
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '24', '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', bal], stdin=subprocess.PIPE)
    ones = np.ones((H, W), np.float32); n = len(frames)
    for i, f in enumerate(frames):
        t = i / (n - 1); s_ = t * t * (3 - 2 * t); M = (1 - s_) * M0 + s_ * M1
        w = cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
        m = cv2.GaussianBlur(cv2.erode(cv2.warpAffine(ones, M, (W, H), borderValue=0), np.ones((3, 3)), iterations=4), (0, 0), 6)[..., None]
        fill = (1 - s_) * A_end.astype(np.float32) + s_ * C0.astype(np.float32)
        p.stdin.write(np.clip(w * m + fill * (1 - m), 0, 255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()
    def dur(x): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', x]))
    da, db_, dc = dur(a), dur(bal), dur(c); hold = 20 - da - dc + 1.0
    mid = os.path.join(tmp, 'mid.mp4'); f0 = os.path.join(tmp, 'f0.png')
    sc = f'scale={W}:{H}:flags=lanczos'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', a, '-i', bal, '-i', c, '-filter_complex',
        f'[0:v]{sc},fps=24,settb=AVTB,format=yuv420p[a];[1:v]setpts=PTS*{hold}/{db_},fps=24,settb=AVTB,format=yuv420p[b];[2:v]{sc},fps=24,settb=AVTB,format=yuv420p[c];'
        f'[a][b]xfade=transition=fade:duration=0.5:offset={da-0.5}[ab];[ab][c]xfade=transition=fade:duration=0.5:offset={da+hold-1.0},trim=end_frame=480,setpts=PTS-STARTPTS[v]',
        '-map', '[v]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-r', '24', mid], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', mid, '-vf', 'select=eq(n\\,0)', '-vframes', '1', f0], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', mid, '-loop', '1', '-t', '1', '-i', f0, '-filter_complex',
        '[0:v]fps=24,settb=AVTB,format=yuv420p[m];[1:v]fps=24,settb=AVTB,format=yuv420p[s];[m][s]xfade=transition=fade:duration=0.5:offset=19.5,trim=end_frame=479,setpts=PTS-STARTPTS[v]',
        '-map', '[v]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-r', '24', '-movflags', '+faststart', out], check=True)
    print('wrote', out, '(479 frames: plays as a seamless 20 s loop)')

if __name__ == '__main__': main()
