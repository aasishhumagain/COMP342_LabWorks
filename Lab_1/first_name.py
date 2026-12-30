"""Algorithm for writing Aasish using polygons

- Initialize GLFW and create an OpenGL window.
- Set a dark background and use glOrtho() to make a 27 by 7 drawing area.
- Center the drawing area using glViewport() and clear the window.
- Set the fill color to blue using glColor3f(0.20, 0.45, 1.00).
- For each stroke of a letter, use the polygon() function.
  - Start the polygon with glBegin(GL_POLYGON).
  - Pass each corner (x, y) to glVertex2f(x, y) in order.
  - Call glEnd() to finish the filled polygon.
- Draw A using two slanted polygons and a rectangular crossbar.
- Use five rectangles to draw the lowercase a.
- Call draw_s(11) to draw the first s.
- Draw i using one rectangle for the stem and another for the dot.
- Call draw_s(18) to draw the second s.
- Draw h using two vertical rectangles and one horizontal rectangle.
- Display the name and keep it centered until the window is closed.
"""

import glfw
from OpenGL.GL import (
    GL_COLOR_BUFFER_BIT,
    GL_POLYGON,
    glBegin,
    glClear,
    glClearColor,
    glColor3f,
    glEnd,
    glOrtho,
    glVertex2f,
    glViewport,
)


def polygon(*vertices):
    glBegin(GL_POLYGON)
    for x, y in vertices:
        glVertex2f(x, y)
    glEnd()


def rectangle(left, bottom, right, top):
    polygon((left, bottom), (right, bottom), (right, top), (left, top))


def draw_s(x):
    rectangle(x, 4, x + 4, 5)
    rectangle(x, 3, x + 1, 4)
    rectangle(x, 2, x + 4, 3)
    rectangle(x + 3, 1, x + 4, 2)
    rectangle(x, 0, x + 4, 1)


def draw_name():
    glColor3f(0.20, 0.45, 1.00)  # Blue

    # A: two slanted strokes and a crossbar
    polygon((0, 0), (1, 0), (3, 7), (2, 7))
    polygon((4, 0), (5, 0), (3, 7), (2, 7))
    rectangle(1, 2, 4, 3)

    # a
    rectangle(6, 4, 10, 5)
    rectangle(9, 0, 10, 4)
    rectangle(6, 2, 9, 3)
    rectangle(6, 1, 7, 2)
    rectangle(6, 0, 9, 1)

    draw_s(11)

    # i
    rectangle(16, 0, 17, 5)
    rectangle(16, 6, 17, 7)

    draw_s(18)

    # h
    rectangle(23, 0, 24, 7)
    rectangle(24, 4, 27, 5)
    rectangle(26, 0, 27, 4)


def main():
    if not glfw.init():
        raise RuntimeError("Could not initialize GLFW.")

    try:
        window = glfw.create_window(792, 312, "Aasish", None, None)
        if not window:
            raise RuntimeError("Could not create an OpenGL window.")

        glfw.make_context_current(window)
        glClearColor(0.08, 0.08, 0.08, 1.0)
        glOrtho(0, 27, 0, 7, -1, 1)

        while not glfw.window_should_close(window):
            # Center the 27 by 7 grid with a three-unit margin on each side.
            width, height = glfw.get_framebuffer_size(window)
            scale = min(width / 33, height / 13)
            w, h = int(27 * scale), int(7 * scale)
            glViewport((width - w) // 2, (height - h) // 2, w, h)

            glClear(GL_COLOR_BUFFER_BIT)
            draw_name()
            glfw.swap_buffers(window)
            glfw.wait_events()
    finally:
        glfw.terminate()


if __name__ == "__main__":
    main()
