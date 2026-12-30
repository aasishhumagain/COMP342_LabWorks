"""5. Pie chart using OpenGL

- Create an OpenGL window.
- Use the same student counts as the histogram, [2, 4, 7, 5, 2].
- Find the total using total = sum(counts).
- Take (0, 0) as the center and set radius = 0.75 and start = 0.
- Repeat the following steps for each group.
  - Calculate fraction = counts[i] / total and angle = fraction * 360.
    For example, 7 out of 20 students take up 35% of the circle, or 126 degrees.
  - Choose a color and start the slice with glBegin(GL_TRIANGLE_FAN).
  - Plot the center first.
  - For each step in range(101), find direction = radians(start + angle * step / 100).
  - Plot each point on the arc at (radius * cos(direction), radius * sin(direction)).
  - Call glEnd() and write the time interval and percentage inside the slice.
  - Set start += angle so the next slice begins where this one ends.
- Display the pie chart until the window is closed.
"""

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

        # Join the center to 101 points along the arc.
        glBegin(GL_TRIANGLE_FAN)
        glVertex2f(0, 0)
        for step in range(101):
            direction = radians(start + angle * step / 100)
            glVertex2f(radius * cos(direction), radius * sin(direction))
        glEnd()

        # Place the group and percentage halfway around the slice.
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
