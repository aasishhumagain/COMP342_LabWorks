from OpenGL.GL import glColor3f
from lab_window import SCALE, draw_points, show_window, to_grid


def midpoint_circle(cx, cy, radius):
    cx, cy = to_grid(cx, cy)
    x = 0
    y = round(radius * SCALE)
    p = 1 - y
    points = []

    while x <= y:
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
