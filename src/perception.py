"""Canny -> lane polyfit -> CTE + heading error."""
import cv2, numpy as np


def perceive(frame):
    g = cv2.Canny(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY), 50, 150)
    h, w = g.shape
    ys, xs = np.where(g[h // 2:, :] > 0)
    if len(xs) < 50:
        return 0.0, 0.0
    c = np.polyfit(ys, xs, 2)          # x = a*y^2 + b*y + c
    e_cte = (c[2] - w / 2) / (w / 2)
    e_head = float(np.arctan(c[1]))
    return float(e_cte), e_head