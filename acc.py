"""Steady-state decisions from the ACC lab. All inputs use SI units."""
from typing import NamedTuple


class Decision(NamedTuple):
    mode: str
    accelerate: int
    decelerate: int
    brake: int
    warning: int


def following_distance(ego, lead):
    closing = max(ego - lead, 0.0)
    return 3.0 * ego + closing**2 / (2 * 4.0)


def decide(ego, target, lead, detected, gap):
    """Evaluate one input sample, without chart initialization or transition delays."""
    if detected and gap <= 5:
        return Decision("Braking", 0, 1, 1, 1)
    if detected and gap <= following_distance(ego, lead):
        return Decision("Follow/near", 0, 1, 0, 0)
    mode = "Follow/far" if detected else "Cruise"
    return Decision(mode, int(ego < target), int(ego > target), 0, 0)


if __name__ == "__main__":
    print("Ego 25 m/s | target 28 m/s | lead 20 m/s")
    print(f"Following distance: {following_distance(25, 20)} m")
    print("Time     Gap   Mode           A D F W")
    for t, gap in enumerate([100, 80, 50, 3]):
        mode, *flags = decide(25, 28, 20, True, gap)
        print(f"{25*t:2d} s   {gap:3d} m   {mode:13}", *flags)
