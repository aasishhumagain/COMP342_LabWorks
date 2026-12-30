"""Window and drawing helpers shared by the five OpenGL exercises."""

import glfw
from OpenGL.GL import (
    GL_COLOR_BUFFER_BIT, GL_POINTS, glBegin, glClear, glClearColor,
    glEnd, glPointSize, glRasterPos2f, glVertex2f, glViewport,
)
from OpenGL.GLUT import (
    GLUT_BITMAP_HELVETICA_18, glutBitmapCharacter, glutBitmapWidth, glutInit,
)


# OpenGL uses -1 to 1. On our grid, the same range is -300 to 300.
SCALE = 300


def to_grid(x, y):
    return round(x * SCALE), round(y * SCALE)


def draw_points(points):
    glBegin(GL_POINTS)
    for x, y in points:
        glVertex2f(x / SCALE, y / SCALE)
    glEnd()


def label(x, y, text):
    """Center a line of text at the given horizontal position."""
    font = GLUT_BITMAP_HELVETICA_18
    width = sum(glutBitmapWidth(font, ord(letter)) for letter in text)
    side = min(glfw.get_framebuffer_size(glfw.get_current_context()))
    glRasterPos2f(x - width / side, y)
    for letter in text:
        glutBitmapCharacter(font, ord(letter))


def show_window(title, draw):
    if not glfw.init():
        raise RuntimeError("Could not start GLFW.")

    try:
        window = glfw.create_window(600, 600, title, None, None)
        if not window:
            raise RuntimeError("Could not open the window.")

        glfw.make_context_current(window)
        glutInit()  # Use GLUT's built-in font for labels.
        glClearColor(1, 1, 1, 1)

        while not glfw.window_should_close(window):
            width, height = glfw.get_framebuffer_size(window)
            side = min(width, height)
            if side > 0:
                # A square viewport keeps the same scale on both axes.
                glViewport((width - side) // 2, (height - side) // 2, side, side)
                glPointSize(max(1, side / SCALE))
                glClear(GL_COLOR_BUFFER_BIT)
                draw()
                glfw.swap_buffers(window)
            glfw.wait_events()
    finally:
        glfw.terminate()
