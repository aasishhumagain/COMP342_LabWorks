from math import cos, radians, sin
from OpenGL.GL import GL_TRIANGLE_FAN, glBegin, glColor3f, glEnd, glVertex2f
from histogram import COLORS, GROUPS, count_students
from lab_window import label, show_window


def draw():
    counts = count_students()
    total = sum(counts)
    radius = 0.75
    start = 0

    for i in range(len(GROUPS)):
        fraction = counts[i] / total
        angle = fraction * 360
        glColor3f(*COLORS[i])

        glBegin(GL_TRIANGLE_FAN)
        glVertex2f(0, 0)
        for step in range(101):
            direction = radians(start + angle * step / 100)
            glVertex2f(radius * cos(direction), radius * sin(direction))
        glEnd()

        middle = radians(start + angle / 2)
        x = 0.49 * cos(middle)
        y = 0.49 * sin(middle)
        glColor3f(1, 1, 1)
        label(x, y + 0.01, GROUPS[i])
        label(x, y - 0.07, f"{fraction:.0%}")
        start += angle

    glColor3f(0.1, 0.1, 0.2)
    label(0, 0.85, "Travel time to college (minutes)")


if __name__ == "__main__":
    show_window("Pie Chart", draw)
