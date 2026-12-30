"""1. Digital Differential Analyzer (DDA) line

Algorithm
- Initialize GLFW and create a 600 by 600 OpenGL window.
- Set the background to white and the line color to blue.
- Define the starting point (x1, y1) and the ending point (x2, y2)
  using normalized coordinates between -1 and 1.
- Convert each coordinate to a grid value using round(coordinate * SCALE),
  where SCALE = 300.
- Calculate the differences dx = x2 - x1 and dy = y2 - y1.
- Calculate the number of steps using steps = max(abs(dx), abs(dy)).
- If steps = 0, save only the starting point and skip the increment calculations.
- Otherwise, calculate x_step = dx / steps and y_step = dy / steps.
- Initialize the current position to x = x1 and y = y1.
- For a nonzero line, repeat the following steps (steps + 1) times
  to include both endpoints.
  - Save the point (round(x), round(y)).
  - Update x = x + x_step.
  - Update y = y + y_step.
- Begin drawing the saved points using glBegin(GL_POINTS).
- Plot each point using glVertex2f(x / SCALE, y / SCALE).
- End the drawing operation using glEnd().
- Display the line using glfw.swap_buffers(window).
- Keep the window open until the user closes it.
- Call glfw.terminate() to end the program.
"""

from OpenGL.GL import glColor3f
from lab_window import draw_points, show_window, to_grid


def dda(x1, y1, x2, y2):
    x1, y1 = to_grid(x1, y1)
    x2, y2 = to_grid(x2, y2)

    dx = x2 - x1
    dy = y2 - y1
    steps = max(abs(dx), abs(dy))
    if steps == 0:
        return [(x1, y1)]

    x_step = dx / steps
    y_step = dy / steps
    x, y = x1, y1
    points = []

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
