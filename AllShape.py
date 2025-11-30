import OpenGL
from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *

def draw_axes():
    glColor3f(1.0, 1.0, 1.0)  # White color for axes
    glBegin(GL_LINES)
    glVertex2f(-10, 0)  # x-axis
    glVertex2f(10, 0)
    glVertex2f(0, -10)  # y-axis
    glVertex2f(0, 10)
    glEnd()

def draw_points():
    glColor3f(1.0, 0.0, 0.0)  # Red color for points
    glPointSize(5)
    glBegin(GL_POINTS)
    glVertex2f(5,4)  # (5, 4)
    glVertex2f(4,6)
    glEnd()


def draw_square():
    glColor3f(0.0, 1.0, 0.0)  # Green color for lines
    glBegin(GL_LINES)
    glVertex2f(1, 1)  # Line from (1, 1) to (6, 6)
    glVertex2f(5,1)

    glVertex2f(5,1)
    glVertex2f(5,5)

    glVertex2f(5,5)
    glVertex2f(1,5)

    glVertex2f(1,5)
    glVertex2f(1,1)

    glEnd()


def draw_V():
    glColor3f(0.0, 1.0, 0.0)  # Green color for lines
    glBegin(GL_LINES)

    glVertex2f(2,4) 
    glVertex2f(5,1)

    glVertex2f(5,1)
    glVertex2f(8,4)

    glEnd()


def draw_triangle():
    glColor3f(0.0,0.0,1.0)
    glBegin(GL_LINES)

    glVertex2f(2,1)
    glVertex2f(6,1)

    glVertex2f(6,1)
    glVertex2f(4,5)

    glVertex2f(4,5)
    glVertex2f(2,1)

    glEnd()


def display():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    
    draw_axes()
    draw_triangle()
    glFlush()
    glutSwapBuffers()

def reshape(width, height):
    glViewport(0, 0, width, height)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(-10, 10, -10, 10, -1, 1)
    glMatrixMode(GL_MODELVIEW)

glutInit()  # Initialize GLUT
glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
glutInitWindowSize(500, 500)
glutCreateWindow(b"Plotting with PyOpenGL")
glEnable(GL_DEPTH_TEST)
glClearColor(0.0, 0.0, 0.0, 1.0)
glutDisplayFunc(display)
glutReshapeFunc(reshape)
glutMainLoop()