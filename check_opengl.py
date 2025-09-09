import glfw
from OpenGL.GL import *


def main():
    if not glfw.init():
        raise RuntimeError("Falha ao inicializar GLFW")

    window = glfw.create_window(100, 100, "Check OpenGL", None, None)
    if not window:
        glfw.terminate()
        raise RuntimeError("Falha ao criar janela OpenGL")

    glfw.make_context_current(window)
    version = glGetString(GL_VERSION).decode("utf-8")
    renderer = glGetString(GL_RENDERER).decode("utf-8")
    vendor = glGetString(GL_VENDOR).decode("utf-8")

    print(f"✅ OpenGL Version: {version}")
    print(f"✅ Renderer: {renderer}")
    print(f"✅ Vendor: {vendor}")

    glfw.destroy_window(window)
    glfw.terminate()


if __name__ == "__main__":
    main()
