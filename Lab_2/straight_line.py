from ctypes import POINTER, WinDLL, byref
from ctypes.wintypes import BOOL, DWORD, HDC, LPCSTR, SIZE

import glfw
from OpenGL.GL import (
    GL_COLOR_BUFFER_BIT,
    GL_LINES,
    glBegin,
    glCallList,
    glClear,
    glClearColor,
    glColor3f,
    glEnd,
    glGenLists,
    glRasterPos2f,
    glVertex2f,
    glViewport,
)


def load_label(text):
    opengl = WinDLL("opengl32")
    gdi = WinDLL("gdi32")
    opengl.wglGetCurrentDC.restype = HDC
    opengl.wglUseFontBitmapsA.argtypes = (HDC, DWORD, DWORD, DWORD)
    opengl.wglUseFontBitmapsA.restype = BOOL
    gdi.GetTextExtentPoint32A.argtypes = (HDC, LPCSTR, DWORD, POINTER(SIZE))
    gdi.GetTextExtentPoint32A.restype = BOOL
    # Measure the same Windows device-context font that OpenGL will draw.
    size = SIZE()
    device_context = opengl.wglGetCurrentDC()
    glyph_base = glGenLists(95)
    if not gdi.GetTextExtentPoint32A(device_context, text, len(text), byref(size)):
        raise RuntimeError("Could not measure the label.")
    if not opengl.wglUseFontBitmapsA(device_context, 32, 95, glyph_base):
        raise RuntimeError("Could not create OpenGL font bitmaps.")
    return [glyph_base + character - 32 for character in text], size.cx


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
        label, label_width = load_label(b"Aasish")

        while not glfw.window_should_close(window):
            width, height = glfw.get_framebuffer_size(window)
            glViewport(0, 0, width, height)
            glClear(GL_COLOR_BUFFER_BIT)

            # Coordinates range from -1 to 1, with (0, 0) at the center.
            glColor3f(1.0, 1.0, 1.0)
            glBegin(GL_LINES)
            glVertex2f(-0.75, 0.0)
            glVertex2f(0.75, 0.0)
            glEnd()

            if width > 0:
                glRasterPos2f(-label_width / width, 0.08)
                for glyph in label:
                    glCallList(glyph)

            glfw.swap_buffers(window)
            glfw.poll_events()
    finally:
        glfw.terminate()


if __name__ == "__main__":
    main()
