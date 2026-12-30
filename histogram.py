"""4. Histogram using the DDA line function

Algorithm
- Initialize GLFW and create a 600 by 600 OpenGL window.
- Store the travel times of 20 students in the list TIMES.
- Divide the times into five intervals of 0-9, 10-19, 20-29, 30-39
  and 40-49 minutes.
- Initialize the frequency of each interval to zero.
- Repeat the following steps for every travel time.
  - Find the interval using group = minutes // 10.
  - Increase counts[group] by 1.
- The sample data gives counts = [2, 4, 7, 5, 2].
- Set the base of the bars to bottom = -0.70 and the grid scale to 300.
- Calculate the width of each bar using bar_width = 1.50 / len(GROUPS).
- Calculate the height per student using unit_height = 1.30 / max(counts).
- Repeat the following steps for each interval i, starting at i = 0.
  - Calculate left = -0.75 + i * bar_width and right = left + bar_width.
  - Calculate the bar height using height = counts[i] * unit_height.
  - Select the color of the bar using glColor3f().
  - Starting at row = 0, draw round(height * SCALE) horizontal lines.
    - Calculate y = bottom + row / SCALE.
    - Use the DDA function to draw a line from (left, y) to (right, y).
    - Increase row by 1.
  - Display the interval below the bar.
- Draw the horizontal and vertical axes using the DDA line function.
- Label the horizontal axis with travel time and the vertical axis with
  the number of students. Mark the frequencies from 0 to 7.
- Display the histogram using glfw.swap_buffers(window).
- Keep the window open until the user closes it.
- Call glfw.terminate() to end the program.
"""

from OpenGL.GL import glColor3f
from dda_line import draw_line
from lab_window import SCALE, label, show_window


# Travel times to college for 20 students, in whole minutes.
TIMES = [4, 8, 10, 12, 14, 17, 20, 20, 22, 23,
         25, 27, 29, 30, 32, 34, 36, 38, 40, 45]
GROUPS = ["0-9", "10-19", "20-29", "30-39", "40-49"]
COLORS = [
    (0.12, 0.35, 0.85),  # Blue
    (0.00, 0.48, 0.40),  # Teal
    (0.45, 0.25, 0.75),  # Purple
    (0.76, 0.30, 0.06),  # Orange
    (0.71, 0.16, 0.35),  # Red
]


def count_students():
    counts = [0] * len(GROUPS)
    for minutes in TIMES:
        group = minutes // 10  # For example, 23 minutes belongs to group 2.
        counts[group] += 1
    return counts


def draw():
    counts = count_students()
    bottom = -0.70
    bar_width = 1.50 / len(GROUPS)
    unit_height = 1.30 / max(counts)

    for i in range(len(GROUPS)):
        left = -0.75 + i * bar_width
        right = left + bar_width
        height = counts[i] * unit_height

        glColor3f(*COLORS[i])
        for row in range(round(height * SCALE)):
            y = bottom + row / SCALE
            draw_line(left, y, right, y)

        glColor3f(0.1, 0.1, 0.2)
        label((left + right) / 2, -0.79, GROUPS[i])

    # Horizontal and vertical axes
    draw_line(-0.75, bottom, 0.80, bottom)
    draw_line(-0.75, bottom, -0.75, 0.70)
    for count in range(max(counts) + 1):
        y = bottom + count * unit_height
        label(-0.82, y - 0.02, str(count))

    label(-0.75, 0.76, "Students")
    label(0, -0.92, "Travel time to college (minutes)")


if __name__ == "__main__":
    show_window("Histogram using DDA", draw)
