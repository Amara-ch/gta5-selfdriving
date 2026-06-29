import yaml, cv2, time
from capture import grab
from perception import perceive
from control import stanley, PID
from output import steer

cfg = yaml.safe_load(open("config.yaml"))
pid = PID(cfg["control"]["kp"], cfg["control"]["ki"], cfg["control"]["kd"])
v = cfg["control"]["target_speed"]

while True:
    t = time.time()
    f = grab(cfg["capture"]["region"], cfg["capture"]["size"])
    if f is None:
        continue
    e_cte, e_head = perceive(f)
    s = stanley(e_cte, e_head, v)
    steer(s)

    h, w = f.shape[:2]
    cv2.line(f, (w // 2, h), (int(w // 2 + s * 80), h // 2), (0, 255, 0), 2)
    cv2.putText(f, f"cte:{e_cte:+.2f} head:{e_head:+.2f} steer:{s:+.2f}",
                (5, 18), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 255, 0), 1)
    cv2.putText(f, f"fps:{1/(time.time()-t+1e-3):.0f}", (5, 38),
                cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 255, 0), 1)
    cv2.imshow("AI", f)
    if cv2.waitKey(1) == 27:
        break
cv2.destroyAllWindows()