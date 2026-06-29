"""Screen capture: dxcam (fast) with mss fallback."""
import numpy as np, cv2
try:
    import dxcam
    _cam = dxcam.create()
except Exception:
    _cam = None
import mss


def grab(region, size):
    if _cam is not None:
        f = _cam.grab()
        if f is None:
            return None
        f = cv2.cvtColor(f, cv2.COLOR_RGB2BGR)
    else:
        with mss.mss() as s:
            x, y, w, h = region
            shot = s.grab({"left": x, "top": y, "width": w, "height": h})
            f = np.array(shot)[:, :, :3]
    return cv2.resize(f, tuple(size))