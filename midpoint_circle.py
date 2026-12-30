"""3. Midpoint circle drawing algorithm

Algorithm
- Initialize GLFW and create a 600 by 600 OpenGL window.
- Set the background to white and the circle color to blue.
- Define the center (cx, cy) = (0, 0) and radius = 0.7 in normalized units.
- Set SCALE = 300. Multiply the center coordinates and radius by SCALE
  and round each result to the nearest integer.
- Initialize x = 0 and y = the radius in grid units.
- Calculate the initial decision parameter p = 1 - y.
- Repeat the following steps while x <= y.
  - Save the eight points obtained by reflecting (x, y) around the center.
    (cx + x, cy + y)    (cx - x, cy + y)
    (cx + x, cy - y)    (cx - x, cy - y)
    (cx + y, cy + x)    (cx - y, cy + x)
    (cx + y, cy - x)    (cx - y, cy - x)
  - Increase x by 1.
  - If p < 0, update p = p + 2 * x + 1.
  - Otherwise, decrease y by 1 and update p = p + 2 * (x - y) + 1.
- Begin drawing the circle using glBegin(GL_POINTS).
- Plot each saved point using glVertex2f(x / SCALE, y / SCALE).
- End the drawing operation using glEnd().
- Display the circle using glfw.swap_buffers(window).
- Keep the window open until the user closes it.
- Call glfw.terminate() to end the program.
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
