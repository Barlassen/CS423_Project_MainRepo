import cv2
import numpy as np
import pytest

from docloc_core.rectify import estimate_aspect_ratio, warp_document


def quad(x0, y0, x1, y1):
    return np.array([[x0, y0], [x1, y0], [x1, y1], [x0, y1]], dtype=np.float32)


def project_page(w, h, rvec, t, f, size):
    R, _ = cv2.Rodrigues(np.asarray(rvec, dtype=np.float64))
    pts = np.array([[0, 0, 0], [w, 0, 0], [w, h, 0], [0, h, 0]], dtype=np.float64)
    pts -= [w / 2, h / 2, 0]
    K = np.array([[f, 0, size[0] / 2], [0, f, size[1] / 2], [0, 0, 1]])
    x = (K @ (pts @ R.T + t).T).T
    return (x[:, :2] / x[:, 2:]).astype(np.float32)


@pytest.mark.parametrize("w,h,rvec,f", [
    (210, 297, (0.4, 0.2, 0.1), 1500),
    (297, 210, (-0.5, 0.3, 0.8), 1000),
    (85.6, 54, (0.2, -0.6, -0.3), 1200),
])
def test_aspect_ratio_from_perspective(w, h, rvec, f):
    size = (1920, 1080)
    c = project_page(w, h, rvec, [5, -3, 450], f, size)
    assert estimate_aspect_ratio(c, size) == pytest.approx(w / h, rel=1e-3)


def test_aspect_ratio_fronto_parallel_falls_back():
    c = quad(100, 50, 400, 250)
    assert estimate_aspect_ratio(c, (640, 480)) == pytest.approx(1.5)


def test_warp_document_shape_and_content():
    size = (1280, 720)
    c = project_page(210, 297, (0.3, -0.2, 0.05), [0, 0, 500], 1100, size)
    image = np.zeros((size[1], size[0], 3), dtype=np.uint8)
    cv2.fillConvexPoly(image, np.round(c).astype(np.int32), (255, 255, 255))
    page = warp_document(image, c, long_side=600)
    assert page.shape[0] == 600
    assert page.shape[1] == pytest.approx(600 * 210 / 297, abs=1)
    # The page fills the output, apart from a thin rim from rounding.
    assert page[5:-5, 5:-5].mean() > 250
