"""Stanley steer + PID throttle (CPU only)."""
import numpy as np


def stanley(e_cte, e_head, v, k=0.4, k_h=1.2, eps=1e-3):
    return float(np.clip(k_h * e_head + np.arctan(k * e_cte / (v + eps)), -1, 1))


class PID:
    def __init__(self, kp, ki, kd):
        self.kp, self.ki, self.kd = kp, ki, kd
        self.i = 0.0
        self.e = 0.0

    def step(self, err):
        self.i += err
        d = err - self.e
        self.e = err
        return self.kp * err + self.ki * self.i + self.kd * d