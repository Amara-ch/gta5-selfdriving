"""vJoy analog output; safe print fallback if vJoy missing."""
try:
    import pyvjoy
    J = pyvjoy.VJoyDevice(1)
except Exception:
    J = None


def steer(v):
    if J:
        J.set_axis(0x30, int(16384 * (1 + v)))
    else:
        print(f"steer={v:+.2f}")