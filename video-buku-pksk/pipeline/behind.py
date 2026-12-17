"""Gaya C: teks besar di dinding BELAKANG kepala (kepala/tangan/buku di depan teks).
Matte orang = mediapipe selfie_multiclass + beza dengan plate dinding (kamera statik), dilicinkan antara frame.
Guna: python3 pipeline/behind.py aroll_base.mp4 /path/selfie_multiclass_256x256.tflite  -> assets/aroll.mp4"""
import sys, os, subprocess, json, cv2, numpy as np, mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
sys.path.insert(0, os.path.dirname(__file__))
from edl import out_t, out_src, BROLL, PARTS, SPEED
from variants import CFG, SUFFIX, SENT
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src, model = sys.argv[1], sys.argv[2]
W, H, FPS = 1080, 1920, 30
HOOK_END = out_src(49.40)
B1 = out_src(BROLL[1]) or 0
# (mula, tamat, png, animasi)
WIN = [(0.0, HOOK_END, "hook", "settle"), (B1 + 0.25, 99, "end", "rise")]
if CFG:   # varian: tulisan dinding semasa ayat hook (maks 3.6 s) + masa ayat penutup (SC2)
    WIN = [(0.0, min(out_t(PARTS[0][2], PARTS[0][0]), 3.6), "hook" + SUFFIX, "settle"),
           (out_src(SENT["SC2"][0]) + 0.2, 99, "end" + SUFFIX, "rise")]
TXT = {n: cv2.imread(f"{ROOT}/assets/behind/{n}.png", -1).astype(np.float32) for _, _, n, _ in WIN}
plate = cv2.GaussianBlur(cv2.resize(cv2.imread(f"{ROOT}/assets/wall-plate.png"), (W, H)).astype(np.float32), (0, 0), 3)
seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
    base_options=BaseOptions(model_asset_path=model), output_confidence_masks=True))

def matte(im):
    r = seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(im, cv2.COLOR_BGR2RGB)))
    s = cv2.resize(1 - r.confidence_masks[0].numpy_view(), (W, H))
    f = cv2.GaussianBlur(im.astype(np.float32), (0, 0), 3)
    # bayang orang di dinding = cahaya turun, warna sama -> abaikan; buku/baju = warna lain atau beza cahaya besar
    cf = f / (f.sum(2, keepdims=True) + 1); cp = plate / (plate.sum(2, keepdims=True) + 1)
    dc = np.abs(cf - cp).max(2) * 255; dl = np.abs(f.mean(2) - plate.mean(2))
    d = np.maximum(dc * 2.2, dl - 40)
    sm = np.clip((s - .35) / .3, 0, 1); dm = np.clip((d - 26) / 16, 0, 1)
    # buang bintik: kekal kawasan beza yang besar (buku) atau yang bersambung dengan badan
    n, lab, st, _ = cv2.connectedComponentsWithStats((np.maximum(dm, sm) > .5).astype(np.uint8), 8)
    body = set(np.unique(lab[sm > .5])) - {0}
    keep = np.array([i in body or st[i, cv2.CC_STAT_AREA] > 6000 for i in range(n)]); keep[0] = False
    dm = dm * keep[lab]
    # beza-plate hanya dipercayai dekat badan (buku di tangan); jauh dari badan = dinding/pokok bergoyang -> abaikan
    near = cv2.dilate((sm > .5).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (181, 181))) > 0
    dm = dm * near
    m = np.maximum(sm, dm)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    return cv2.dilate(m, np.ones((5, 5), np.uint8))

def ease(x): x = min(max(x, 0), 1); return 1 - (1 - x) ** 3

def layer(name, kind, t, t0, t1):
    a = TXT[name]
    if kind == "settle":          # frame 0 dah penuh (thumbnail), zoom perlahan 1.06 -> 1
        k, sc, dy, op = ease(t / .6), None, 0, 1.0
        sc = 1.06 - .06 * k
    else:                         # naik + muncul
        k = ease((t - t0) / .55); sc = 1.0; dy = 70 * (1 - k); op = k
    op *= min(1, max(0, (t1 - t) / .15)) if t1 < 90 else 1
    cy = 700
    M = np.float32([[sc, 0, W / 2 * (1 - sc)], [0, sc, cy * (1 - sc) + dy]])
    return cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0)), op

dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src]))
dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
out = f"{ROOT}/assets/aroll{SUFFIX}.mp4"
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                        "-i", src, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "14", "-preset", "medium", "-g", "15",
                        "-pix_fmt", "yuv420p", "-c:a", "copy", out + ".tmp.mp4"], stdin=subprocess.PIPE)
n, prev, used = 0, None, 0
while True:
    buf = dec.stdout.read(W * H * 3)
    if len(buf) < W * H * 3: break
    t = n / FPS; im = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
    win = next((w for w in WIN if w[0] <= t < w[1]), None)
    if win:
        m = matte(im)
        if prev is not None: m = np.maximum(m, prev * .55) * .7 + m * .3   # stabil antara frame
        prev = m; mm = cv2.GaussianBlur(m, (0, 0), 1.8)
        L, op = layer(win[2], win[3], t, win[0], win[1])
        al = (L[:, :, 3:] / 255.) * op * (1 - mm[:, :, None]) * .94
        im = (im * (1 - al) + L[:, :, :3] * al).astype(np.uint8); used += 1
    else: prev = None
    enc.stdin.write(im.tobytes()); n += 1
enc.stdin.close(); enc.wait(); os.replace(out + ".tmp.mp4", out)
print("frames", n, "dgn teks", used)
os._exit(0)
