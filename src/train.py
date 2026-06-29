"""Train GRU on data/log.csv (5-frame windows -> steer)."""
import numpy as np, torch
from model import SteerGRU

d = np.loadtxt("data/log.csv", delimiter=",")    # idx,cte,head
X = d[:, 1:3]; W = 5
xs = np.array([X[i:i + W] for i in range(len(X) - W)])
ys = np.array([X[i + W, 0] for i in range(len(X) - W)])   # next cte as target
xs, ys = torch.tensor(xs).float(), torch.tensor(ys).float().unsqueeze(1)

m = SteerGRU(); opt = torch.optim.Adam(m.parameters(), 1e-3); loss = torch.nn.MSELoss()
for e in range(200):
    opt.zero_grad(); l = loss(m(xs), ys); l.backward(); opt.step()
    if e % 50 == 0: print(f"ep{e} loss {l.item():.4f}")
torch.save(m.state_dict(), "model.pt"); print("saved model.pt")