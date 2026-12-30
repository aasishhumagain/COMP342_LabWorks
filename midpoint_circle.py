"""3. Midpoint circle drawing algorithm

Algorithm
1. Convert the normalized center and radius to grid units.
2. Start at x = 0, y = radius and set the decision value p = 1 - radius.
3. Plot all eight reflections of (x, y) around the center.
4. Increase x by 1. If p < 0, add 2*x + 1 to p.
   Otherwise, decrease y by 1 and add 2*(x - y) + 1 to p.
5. Repeat steps 3 and 4 while x <= y.
"""

from OpenGL.GL import glColor3f
from lab_window import SCALE, draw_points, show_window, to_grid


def midpoint_circle(cx, cy, radius):
    cx, cy = to_grid(cx, cy)
    x = 0
    y = round(radius * SCALE)
    p = 1 - y
    points = []

    while x <= y:
        # One calculated point gives us eight points by symmetry.
        points.extend([
            (cx + x, cy + y), (cx - x, cy + y),
            (cx + x, cy - y), (cx - x, cy - y),
            (cx + y, cy + x), (cx - y, cy + x),
            (cx + y, cy - x), (cx - y, cy - x),
        ])

        x += 1
        if p < 0:
            p += 2 * x + 1
        else:
            y -= 1
            p += 2 * (x - y) + 1

    return points


def draw():
    glColor3f(0.12, 0.35, 0.85)
    draw_points(midpoint_circle(0, 0, 0.7))


if __name__ == "__main__":
    show_window("Midpoint Circle", draw)
