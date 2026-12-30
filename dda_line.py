"""1. Digital Differential Analyzer (DDA) line

Algorithm
1. Convert the two normalized endpoints to grid coordinates.
2. Find dx and dy by subtracting the starting point from the ending point.
3. Set steps to the larger of |dx| and |dy|. If zero, plot one point.
4. Divide dx and dy by steps to get the increments for x and y.
5. Plot the rounded position, add both increments and repeat to the endpoint.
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
