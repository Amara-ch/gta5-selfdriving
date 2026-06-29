"""Tiny GRU: 5-frame window -> steering. CPU-friendly (P500-safe)."""
import torch, torch.nn as nn


class SteerGRU(nn.Module):
    def __init__(self, feat=2, hidden=32, layers=1):
        super().__init__()
        self.gru = nn.GRU(feat, hidden, layers, batch_first=True)
        self.fc = nn.Linear(hidden, 1)

    def forward(self, x):           # x: [B, 5, 2] = (cte, head) window
        o, _ = self.gru(x)
        return torch.tanh(self.fc(o[:, -1]))   # steer in [-1, 1]