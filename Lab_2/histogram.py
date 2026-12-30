"""4. Histogram using DDA

- Create an OpenGL window.
- Store the travel times of 20 students in the Python list TIMES.
- Group the times into 0-9, 10-19, 20-29, 30-39 and 40-49 minutes.
- Start with counts = [0, 0, 0, 0, 0].
- For each time, find group = minutes // 10 and add 1 to counts[group].
  For example, 23 // 10 gives 2, so 23 minutes falls in the 20-29 group.
- The five groups have 2, 4, 7, 5 and 2 students.
- Set bar_width = 1.50 / len(GROUPS) and unit_height = 1.30 / max(counts).
- For each group i, draw a bar starting at y = -0.70.
  - Find the height using height = counts[i] * unit_height.
  - Use draw_line(left, y, right, y) to draw a horizontal line with DDA.
  - Move up one grid row at a time and repeat until the bar is filled.
  - Write the time interval below the bar.
- Draw both axes using DDA. Show time on the x-axis and students on the y-axis.
- Display the histogram until the window is closed.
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
        # Fill the bar with horizontal DDA lines, one grid row at a time.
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
