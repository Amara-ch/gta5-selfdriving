"""Log frames + steering for future GRU training."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import cv2
from capture import grab
from perception import perceive

os.makedirs("data", exist_ok=True)
i = 0
log = open("data/log.csv", "a")
while True:
    f = grab([0, 40, 960, 580], [480, 270])
    if f is None:
        continue
    e_cte, e_head = perceive(f)
    cv2.imwrite(f"data/{i:05d}.jpg", f)
    log.write(f"{i},{e_cte},{e_head}\n")
    log.flush()
    cv2.imshow("REC", f)
    i += 1
    if cv2.waitKey(1) == 27:
        break
log.close(); cv2.destroyAllWindows()