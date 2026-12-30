"""1. DDA line drawing algorithm

- Create an OpenGL window using show_window().
- Take (-0.8, -0.5) as the starting point and (0.8, 0.5) as the ending point.
- Use to_grid() to multiply each coordinate by 300 and round it.
- Find dx = x2 - x1 and dy = y2 - y1.
- Calculate the number of steps using steps = max(abs(dx), abs(dy)).
- If steps == 0, return the starting point. The line is just one point.
- Calculate x_step = dx / steps and y_step = dy / steps.
- Start with x, y = x1, y1.
- Repeat the following steps using range(steps + 1).
  - Add (round(x), round(y)) to the list of points.
  - Update x += x_step and y += y_step.
- Use draw_points() to divide the coordinates by 300 and plot them with GL_POINTS.
- Display the line until the window is closed.
"""

from OpenGL.GL import glColor3f
from lab_window import draw_points, show_window, to_grid


def dda(x1, y1, x2, y2):
    x1, y1 = to_grid(x1, y1)
    x2, y2 = to_grid(x2, y2)

    dx = x2 - x1
    dy = y2 - y1
    # Take one step for each grid unit along the longer direction.
    steps = max(abs(dx), abs(dy))
    if steps == 0:
        return [(x1, y1)]

    x_step = dx / steps
    y_step = dy / steps
    x, y = x1, y1
    points = []

    # Round only the saved points so the next step keeps the fractional part.
    for step in range(steps + 1):
        points.append((round(x), round(y)))
        x += x_step
        y += y_step

    return points


def draw_line(x1, y1, x2, y2):
    draw_points(dda(x1, y1, x2, y2))


def draw():
    glColor3f(0.12, 0.35, 0.85)
    draw_line(-0.8, -0.5, 0.8, 0.5)


if __name__ == "__main__":
    show_window("DDA Line", draw)
