"""2. Bresenham's line drawing algorithm

Algorithm
- Initialize GLFW and create a 600 by 600 OpenGL window.
- Define the starting point (x1, y1) and ending point (x2, y2)
  using normalized coordinates between -1 and 1.
- Convert each coordinate to a grid value using round(coordinate * SCALE),
  where SCALE = 300.
- Store the grid endpoints as (x, y) and (end_x, end_y).
- Calculate dx = abs(end_x - x) and dy = abs(end_y - y).
- Set step_x to 1 if end_x > x. Otherwise, set it to -1.
- Set step_y to 1 if end_y > y. Otherwise, set it to -1.
- Save the starting point (x, y).

Case 1. Gentle slope, |m| < 1 (dx > dy)
- Initialize the decision parameter p = 2 * dy - dx.
- Repeat the following steps dx times.
  - Update x = x + step_x.
  - If p >= 0, update y = y + step_y and p = p - 2 * dx.
  - Update p = p + 2 * dy.
  - Save the new point (x, y).

Case 2. Steep slope, |m| >= 1, or a vertical line (dy >= dx)
- Initialize the decision parameter p = 2 * dx - dy.
- Repeat the following steps dy times.
  - Update y = y + step_y.
  - If p >= 0, update x = x + step_x and p = p - 2 * dy.
  - Update p = p + 2 * dx.
  - Save the new point (x, y).

Display
- Begin drawing each line using glBegin(GL_POINTS).
- Plot each saved point using glVertex2f(x / SCALE, y / SCALE).
- End the drawing operation using glEnd().
- Label the two lines and display them using glfw.swap_buffers(window).
- Keep the window open until the user closes it.
- Call glfw.terminate() to end the program.
"""

from OpenGL.GL import glColor3f
from lab_window import draw_points, label, show_window, to_grid


def bresenham(x1, y1, x2, y2):
    x, y = to_grid(x1, y1)
    end_x, end_y = to_grid(x2, y2)
    dx = abs(end_x - x)
    dy = abs(end_y - y)
    step_x = 1 if end_x > x else -1
    step_y = 1 if end_y > y else -1
    points = [(x, y)]

    if dx > dy:  # Gentle slope: |m| < 1
        p = 2 * dy - dx
        for step in range(dx):
            x += step_x
            if p >= 0:
                y += step_y
                p -= 2 * dx
            p += 2 * dy
            points.append((x, y))
    else:  # Steep slope: |m| >= 1, including vertical lines
        p = 2 * dx - dy
        for step in range(dy):
            y += step_y
            if p >= 0:
                x += step_x
                p -= 2 * dy
            p += 2 * dx
            points.append((x, y))

    return points


def draw():
    glColor3f(0.12, 0.35, 0.85)
    draw_points(bresenham(-0.85, -0.25, 0.05, 0.20))
    label(-0.40, -0.45, "|m| < 1")

    glColor3f(0.00, 0.48, 0.40)
    draw_points(bresenham(0.25, 0.70, 0.75, -0.55))
    label(0.50, -0.75, "|m| >= 1")


if __name__ == "__main__":
    show_window("Bresenham Lines", draw)
