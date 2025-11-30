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

def draw_points(x, y):
    glColor3f(1.0, 0.0, 0.0)  # Red color for points
    glPointSize(3)
    glBegin(GL_POINTS)
    glVertex2f(x, y)
    glEnd()
'''
def draw_triangle():
    glColor3f(1.0, 0.0, 0.0)  # Green color for triangle
    glBegin(GL_TRIANGLES)
    glVertex2f(1.0, 1.0)
    glVertex2f(8.0, 1.0)
    glVertex2f(4.0, 7.0)
    glEnd()
'''
def display():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    draw_axes()
    #draw_triangle()
    

    x1, y1 = 1, 1
    x2, y2 = 6, 3

    x=x1
    y=y1

    dx=x2-x1
    dy=y2-y1

    dt=2*(dy-dx)
    ds=2*dy

    d=2*dy-dx

    draw_points(x,y)

    while(x <x2):
        x = x + 1/100
        if d < 0:
            d = d + ds
        else:
            y = y + 1/100
            d = d + dt
    
        draw_points(x, y)
        
            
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