"""Plate dinding bersih (tanpa orang) untuk matte behind.py: median piksel latar sahaja (mask mediapipe) dari frame sampel.
Guna: python3 pipeline/wallplate.py aroll_base.mp4 model.tflite"""
import sys, os, subprocess, cv2, numpy as np, mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src, model = sys.argv[1], sys.argv[2]
seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
    base_options=BaseOptions(model_asset_path=model), output_confidence_masks=True))
sys.path.insert(0, os.path.dirname(__file__))
from edl import out_t, BROLL
B0 = round(out_t(BROLL[0], 'cta') - .3, 2)
w, h = 540, 960
raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", src, "-vf", f"select='between(t,3,{B0})+between(t,46,48.3)',fps=2,scale={w}:{h}",
                               "-f", "rawvideo", "-pix_fmt", "bgr24", "-"])
fr = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)
st = []
for im in fr:
    r = seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(im, cv2.COLOR_BGR2RGB)))
    fg = cv2.resize(1 - r.confidence_masks[0].numpy_view(), (w, h)) > .15
    fg = cv2.dilate(fg.astype(np.uint8), np.ones((31, 31), np.uint8)) > 0
    x = im.astype(np.float32); x[fg] = np.nan; st.append(x)
p = np.nanmedian(np.stack(st), 0)
hole = np.isnan(p).any(2)
p = np.nan_to_num(p).astype(np.uint8)
p = cv2.inpaint(p, hole.astype(np.uint8) * 255, 9, cv2.INPAINT_TELEA)
cv2.imwrite(f"{ROOT}/assets/wall-plate.png", p); print(len(fr), "frame, lubang", hole.mean())
os._exit(0)
