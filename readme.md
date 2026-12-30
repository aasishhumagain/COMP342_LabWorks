<div style="font-family: 'Times New Roman', Times, serif; font-size: 11pt; line-height: 1.4;">

<h1 style="font-size: 11pt;">COMP 342 Computer Graphics Lab</h1>

These seven Python programs use OpenGL to draw lines, letters, a circle and two charts.

<h2 style="font-size: 11pt;">Folder guide</h2>

| Folder | Contents |
| --- | --- |
| [Lab_1](Lab_1/) | Two exercises on drawing a straight line and writing a name with filled polygons. |
| [Lab_2](Lab_2/) | Five exercises on line drawing, circles and charts. The shared [lab_window.py](Lab_2/lab_window.py) opens the window, converts coordinates and draws points and labels. |
| [Lab_Reports](Lab_Reports/) | The [Lab 1 report](Lab_Reports/comp_342_1.pdf) includes the question, source code and output for the name exercise. |
| [output/pdf](output/pdf/) | A [printable copy of this README](output/pdf/readme.pdf) in 11-point Times New Roman. |
| \_\_pycache\_\_ | Python stores compiled copies of imported modules here. |

<h2 style="font-size: 11pt;">Lab 1 conclusions</h2>

| Program | Conclusion |
| --- | --- |
| [straight_line.py](Lab_1/straight_line.py) | Both endpoints have a y-coordinate of 0, so the line runs horizontally through the center of the window. The name Aasish appears just above it. |
| [first_name.py](Lab_1/first_name.py) | Filled blue polygons form the letters in Aasish. Calling draw_s() at x = 11 and x = 18 draws the same letter twice in different positions. |

<h2 style="font-size: 11pt;">Lab 2 conclusions</h2>

| Program | Conclusion |
| --- | --- |
| [dda_line.py](Lab_2/dda_line.py) | The line rises 300 grid units in 480 steps. DDA adds 0.625 to y at each step and rounds only the saved point, so the fractional part carries over to the next step. |
| [bresenham_line.py](Lab_2/bresenham_line.py) | For a slope of 0.5, the algorithm steps right each time. For a slope of -2.5, it steps down each time. An integer decision value tells it when to move along the other axis. |
| [midpoint_circle.py](Lab_2/midpoint_circle.py) | The program calculates points for one eighth of the circle. Reflecting them across the axes and diagonals completes the circle with a radius of 210 grid units. |
| [histogram.py](Lab_2/histogram.py) | Stacking horizontal DDA lines fills each bar. The tallest bar shows that 7 of the 20 students take 20-29 minutes to reach college. |
| [pie_chart.py](Lab_2/pie_chart.py) | The 7 students who travel for 20-29 minutes make up 35% of the class. Multiplying 0.35 by 360 gives the largest slice an angle of 126 degrees. |

</div>
