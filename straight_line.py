import glfw
from OpenGL.GL import (
    GL_COLOR_BUFFER_BIT,
    GL_LINES,
    glBegin,
    glClear,
    glClearColor,
    glColor3f,
    glEnd,
    glVertex2f,
    glViewport,
)


def main():
    if not glfw.init():
        raise RuntimeError("Could not initialize GLFW.")

    try:
        # OpenGL 2.1 supports the immediate-mode calls used below.
        glfw.window_hint(glfw.CONTEXT_VERSION_MAJOR, 2)
        glfw.window_hint(glfw.CONTEXT_VERSION_MINOR, 1)
        window = glfw.create_window(640, 480, "OpenGL Straight Line", None, None)
        if not window:
            raise RuntimeError("Could not create an OpenGL window.")

        glfw.make_context_current(window)
        glfw.swap_interval(1)
        glClearColor(0.08, 0.08, 0.08, 1.0)

        while not glfw.window_should_close(window):
            width, height = glfw.get_framebuffer_size(window)
            glViewport(0, 0, width, height)
            glClear(GL_COLOR_BUFFER_BIT)

            # Coordinates range from -1 to 1, with (0, 0) at the center.
            glColor3f(1.0, 1.0, 1.0)
            glBegin(GL_LINES)
            glVertex2f(-0.75, -0.5)
            glVertex2f(0.75, 0.5)
            glEnd()

            glfw.swap_buffers(window)
            glfw.poll_events()
    finally:
        glfw.terminate()


if __name__ == "__main__":
    main()
