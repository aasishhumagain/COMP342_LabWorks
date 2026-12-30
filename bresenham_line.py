"""2. Bresenham's line drawing algorithm

Algorithm
1. Convert the endpoints to grid coordinates and plot the first point.
2. Find the absolute distances dx and dy and the direction of each axis.
3. For |m| < 1, start with p = 2*dy - dx. Move one step in x each time.
   If p >= 0, also step in y and subtract 2*dx from p. Then add 2*dy.
4. For |m| >= 1 or a vertical line, swap the roles of x and y in step 3.
5. Plot each new point until the endpoint is reached.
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
