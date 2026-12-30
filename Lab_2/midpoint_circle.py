"""3. Midpoint circle drawing algorithm

- Create an OpenGL window.
- Take (0, 0) as the center and 0.7 as the radius.
- Convert the center and radius to grid units. Here, the radius is 0.7 * 300 = 210.
- Start at the top of the circle with x = 0 and y = 210.
- Set the decision parameter p = 1 - y.
- Repeat the following steps while x <= y.
  - Save (x, y) and (y, x) with all four sign combinations around the center.
    This gives eight positions from one calculation.
  - Increase x by 1.
  - If p < 0, keep y as it is and update p += 2 * x + 1.
  - Otherwise, decrease y by 1 and update p += 2 * (x - y) + 1.
- Plot the saved points using draw_points().
- Display the circle until the window is closed.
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
        # Reflect each point across the axes and diagonals of the circle.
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
