"""Barlas'in slaytlarindaki M3/M4 gorsellerini uretir (CS423-DocLoc klasorunde calistirilir).

    python ~/CS423_Project_MainRepo/sunum/gorsel_uret.py
"""
import sys
from pathlib import Path

import cv2
import numpy as np
import torch

sys.path[:0] = [str(Path.cwd()), str(Path.cwd() / "scripts")]
from demo import load_demo_method  # noqa: E402
from docloc_core.rectify import warp_document  # noqa: E402
from docloc_learned.common import preprocess  # noqa: E402
from docloc_learned.m4 import spatial_softmax  # noqa: E402

OUT = Path(__file__).resolve().parent / "gorseller"
SRC = Path.home() / "CS423/data/raw/smartdoc/background05/paper005/frame_0077.jpeg"
RED = (37, 56, 196)


def quad(img, q, color=RED, t=8):
    img = img.copy()
    p = np.round(q).astype(np.int32)
    cv2.polylines(img, [p.reshape(-1, 1, 2)], True, color, t, cv2.LINE_AA)
    for x, y in p:
        cv2.circle(img, (int(x), int(y)), 18, color, -1, cv2.LINE_AA)
        cv2.circle(img, (int(x), int(y)), 18, (255, 255, 255), 4, cv2.LINE_AA)
    return img


def save(name, img, w=1280):
    h = round(img.shape[0] * w / img.shape[1])
    cv2.imwrite(str(OUT / name), cv2.resize(img, (w, h), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 90])


im = cv2.imread(str(SRC))
H, W = im.shape[:2]
m3, m4 = load_demo_method("m3"), load_demo_method("m4")
save("foto.jpg", im)

with torch.inference_mode():
    prob = torch.sigmoid(m3.model(preprocess(im, m3.size)[None]))[0, 0].numpy()
    heat = spatial_softmax(m4.model(preprocess(im, m4.input_size)[None]).float())[0].numpy()
mask = cv2.resize(prob, (W, H), interpolation=cv2.INTER_LINEAR)
save("m3_maske.jpg", cv2.cvtColor((mask * 255).astype(np.uint8), cv2.COLOR_GRAY2BGR))
q3, q4 = m3.predict(im), m4.predict(im)
save("m3_kose.jpg", quad(im, q3))

a = np.zeros((H, W), np.float32)
for h in heat:
    a = np.maximum(a, cv2.resize(h / h.max(), (W, H), interpolation=cv2.INTER_CUBIC).clip(0, 1))
dark = im.astype(np.float32) * 0.55
over = dark * (1 - a[..., None]) + np.array([40, 90, 255], np.float32) * a[..., None]
save("m4_isi.jpg", over.clip(0, 255).astype(np.uint8), 1600)
save("m4_kose.jpg", quad(im, q4))
save("tarama.jpg", warp_document(im, q3, long_side=1600), 900)
print(heat.shape, q3.round(), q4.round(), sep="\n")
for k in ("m1", "m2"):
    print(k, load_demo_method(k).predict(im))
