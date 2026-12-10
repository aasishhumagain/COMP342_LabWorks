import glfw
from OpenGL.GL import (
    GL_COLOR_BUFFER_BIT,
    GL_POLYGON,
    glBegin,
    glClear,
    glClearColor,
    glColor3f,
    glEnd,
    glLoadIdentity,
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


def draw_name():
    # Each stroke is a convex, filled polygon. Gaps form the letter openings.
    glColor3f(0.20, 0.45, 1.00)

    # A
    polygon((0, 0), (4, 0), (10, 26), (7, 32))
    polygon((14, 0), (18, 0), (11, 32), (7, 32))
    rectangle(4, 10, 14, 14)

    # a, a
    for x in (23, 44):
        rectangle(x, 0, x + 16, 4)
        rectangle(x, 4, x + 4, 14)
        rectangle(x + 4, 10, x + 12, 14)
        rectangle(x + 12, 4, x + 16, 23)
        rectangle(x, 19, x + 12, 23)

    # s
    rectangle(65, 19, 81, 23)
    rectangle(65, 12, 69, 19)
    rectangle(65, 9, 81, 13)
    rectangle(77, 4, 81, 9)
    rectangle(65, 0, 81, 4)

    # i
    rectangle(86, 0, 90, 23)
    rectangle(86, 28, 90, 32)

    # s
    rectangle(95, 19, 111, 23)
    rectangle(95, 12, 99, 19)
    rectangle(95, 9, 111, 13)
    rectangle(107, 4, 111, 9)
    rectangle(95, 0, 111, 4)

    # h
    rectangle(116, 0, 120, 32)
    rectangle(120, 19, 132, 23)
    rectangle(128, 0, 132, 19)


def main():
    if not glfw.init():
        raise RuntimeError("Could not initialize GLFW.")

    try:
        # OpenGL 2.1 supports glBegin(GL_POLYGON).
        glfw.window_hint(glfw.CONTEXT_VERSION_MAJOR, 2)
        glfw.window_hint(glfw.CONTEXT_VERSION_MINOR, 1)
        window = glfw.create_window(640, 360, "Aasish - OpenGL Polygons", None, None)
        if not window:
            raise RuntimeError("Could not create an OpenGL window.")

        glfw.make_context_current(window)
        glfw.swap_interval(1)
        glClearColor(0.08, 0.08, 0.08, 1.0)

        while not glfw.window_should_close(window):
            width, height = glfw.get_framebuffer_size(window)
            if width > 0 and height > 0:
                # Fit the name with a margin and keep its proportions on resize.
                scale = min(width / 152, height / 52)
                half_width = width / (2 * scale)
                half_height = height / (2 * scale)
                glViewport(0, 0, width, height)
                glLoadIdentity()
                glOrtho(66 - half_width, 66 + half_width,
                        16 - half_height, 16 + half_height, -1, 1)
                glClear(GL_COLOR_BUFFER_BIT)
                draw_name()
                glfw.swap_buffers(window)
            glfw.poll_events()
    finally:
        glfw.terminate()


if __name__ == "__main__":
    main()
