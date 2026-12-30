"""5. Pie chart using OpenGL

Algorithm
- Initialize GLFW and create a 600 by 600 OpenGL window.
- Count the students in each travel-time interval using count_students().
  The sample frequencies are [2, 4, 7, 5, 2].
- Calculate the total number of students using total = sum(counts).
- Set the center to (0, 0), the radius to 0.75 and the starting angle to
  start = 0 degrees.
- Repeat the following steps for each interval i, starting at i = 0.
  - Calculate the fraction using fraction = counts[i] / total.
  - Calculate the slice angle in degrees using angle = fraction * 360.
  - Select a color for the slice using glColor3f().
  - Begin drawing the slice using glBegin(GL_TRIANGLE_FAN).
  - Plot the center using glVertex2f(0, 0).
  - For each step from 0 to 100, calculate a point on the arc.
    - Convert the angle to radians using
      direction = radians(start + angle * step / 100).
    - Calculate x = radius * cos(direction) and y = radius * sin(direction).
    - Plot the point using glVertex2f(x, y).
  - End the slice using glEnd().
  - Find the middle of the slice using middle = radians(start + angle / 2).
  - Display the interval and its percentage, fraction * 100, inside the slice.
  - Update start = start + angle for the next slice.
- Display the chart title and show the pie chart using glfw.swap_buffers(window).
- Keep the window open until the user closes it.
- Call glfw.terminate() to end the program.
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
