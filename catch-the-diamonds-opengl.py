import sys
import random
import time
from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *

score = 0
game_over = False
game_paused = False

diamond_r = random.uniform(0.5, 1.0)
diamond_g = random.uniform(0.5, 1.0)
diamond_b = random.uniform(0.5, 1.0)

diamond_x,diamond_y = 400,500
diamond_velocity = random.randint(80,120)
last_frame_time = time.time()

plate_x = 400

def findzone(x1,y1,x2,y2):
    dx = x2-x1 
    dy = y2-y1
    if abs(dx)>abs(dy):
        if dx>=0 and dy>=0:
            return 'zone 0'
        elif dx>=0 and dy<=0:
            return 'zone 7'
        elif dx<0 and dy>0:
            return 'zone 3'
        else:
            return 'zone 4'
    else:
        if dx>=0 and dy>=0:
            return 'zone 1'
        elif dx>=0 and dy<0:
            return 'zone 6'
        elif dx<0 and dy>=0:
            return 'zone 2'
        else:
            return 'zone 5'
def convert_to_0zone(x, y, zone):
    if zone == 'zone 0':
        return x, y
    elif zone == 'zone 1':
        return y, x
    elif zone == 'zone 2':
        return y, -x
    elif zone == 'zone 3':
        return -x, y
    elif zone == 'zone 4':
        return -x, -y
    elif zone == 'zone 5':
        return -y, -x
    elif zone == 'zone 6':
        return -y, x
    elif zone == 'zone 7':
        return x, -y

def convert_from_0zone(x, y, zone):
    if zone == 'zone 0':
        return x, y
    elif zone == 'zone 1':
        return y, x
    elif zone == 'zone 2':
        return -y, x
    elif zone == 'zone 3':
        return -x, y
    elif zone == 'zone 4':
        return -x, -y
    elif zone == 'zone 5':
        return -y, -x
    elif zone == 'zone 6':
        return y, -x
    elif zone == 'zone 7':
        return x, -y

def midpointline(x1,y1,x2,y2):
    zone = findzone(x1,y1,x2,y2)
    x1_n,y1_n = convert_to_0zone(x1,y1,zone)
    x2_n,y2_n = convert_to_0zone(x2,y2,zone)

    
    dx = x2_n - x1_n
    dy = y2_n - y1_n
    d = 2*dy - dx
    incNE = 2*(dy-dx)
    incE = 2*dy
    points = []
    x,y = x1_n,y1_n
    while x<= x2_n:
        x_original,y_original = convert_from_0zone(x,y,zone)
        points.append((x_original,y_original))
        if d>0:
            x+=1
            y+=1
            d+=incNE
        else:
            x+=1
            d+=incE
    if (x2, y2) not in points:
        points.append((x2, y2))
    return points

def draw_point(points):
    
    
    glBegin(GL_POINTS)
    for (x,y) in points:
      glVertex2f(x,y)
    glEnd()
              
def diamond():
    global diamond_x,diamond_y
    glColor3f(diamond_r, diamond_g, diamond_b)

   
    
    dx,dy = 10,10

    top = (diamond_x,diamond_y+dy)
    bottom = (diamond_x,diamond_y-dy)
    right = (diamond_x+dx,diamond_y)
    left = (diamond_x-dx,diamond_y)
    points = []
    points += midpointline(top[0], top[1], right[0], right[1])
    points += midpointline(right[0], right[1], bottom[0], bottom[1])
    points += midpointline(bottom[0], bottom[1], left[0], left[1])
    points += midpointline(left[0], left[1], top[0], top[1])

    draw_point(points)
def plate(game_over = False):
    global plate_x
    if game_over:
        glColor3f(1.0, 0.0, 0.0)  
    else:
        glColor3f(1.0, 1.0, 1.0) 
    plate_width = 150
    plate_height = 20
    x,y = plate_x,50
    dx,dy = plate_width // 2, plate_height // 2
    plate_bottom_left  = (x - dx, y - dy)
    plate_bottom_right = (x + dx, y - dy)
    plate_top_left     = (x - dx, y+dy)
    plate_top_right    = (x + dx, y + dy)
    points = []
    points += midpointline(plate_bottom_left[0], plate_bottom_left[1], plate_bottom_right[0], plate_bottom_right[1])
    points += midpointline(plate_bottom_right[0], plate_bottom_right[1], plate_top_right[0], plate_top_right[1])
    points += midpointline(plate_top_right[0], plate_top_right[1], plate_top_left[0], plate_top_left[1])
    points += midpointline(plate_top_left[0], plate_top_left[1], plate_bottom_left[0], plate_bottom_left[1])
    
    draw_point(points)
def arrow():
    glColor3f(0.0, 0.8, 0.8)
    points = []
    
    
    points += midpointline(50, 570, 90, 570)  
    
   
    points += midpointline(50, 570, 70, 590)  
    points += midpointline(50, 570, 70, 550)  
    
    draw_point(points)

def pause():
    if game_paused:
        glColor3f(1.0, 0.75, 0.0)
        points = []
        points += midpointline(385, 550, 415, 570)
        points += midpointline(385, 590, 415, 570)
        points += midpointline(385, 550, 385, 590)
        draw_point(points)
    else:
      glColor3f(1.0, 0.75, 0.0)
      x1,y1 = 385, 550
      x2,y2 = 385, 590
      x3,y3 = 415, 550
      x4,y4 = 415, 590
      points = []
      points+=midpointline(x1,y1,x2,y2)
      points+=midpointline(x3,y3,x4,y4)
      draw_point(points)
def cross():
    glColor3f(1.0, 0.0, 0.0)
    x1,y1 = 740, 550
    x2,y2 = 790, 590
    x3,y3 = 740, 590
    x4,y4 = 790, 550

    points =[]

    points+=midpointline(x1,y1,x2,y2)
    points+=midpointline(x3,y3,x4,y4)
    draw_point(points)
    
   
def display():
    glClear(GL_COLOR_BUFFER_BIT)
    diamond()
    plate()
    arrow()
    pause()
    cross()
    glFlush()
def diamond_dropping():
    global diamond_x, diamond_y, diamond_velocity, last_frame_time
    global diamond_r, diamond_g, diamond_b, plate_x, score, game_over, game_paused

    current_time = time.time()
    delta_time = current_time - last_frame_time
    last_frame_time = current_time  

    if game_over or game_paused:
       
        return

    diamond_y -= diamond_velocity * delta_time
    diamond_velocity += 5 * delta_time

    diamond_w, diamond_h = 20, 20
    plate_w, plate_h = 150, 20
    plate_y = 50

    if collision(diamond_x, diamond_y, diamond_w, diamond_h, plate_x, plate_y, plate_w, plate_h):
        score += 1
        print('SCORE :', score)
        diamond_y = 580
        diamond_x = random.randint(20, 780)
        diamond_velocity = random.randint(80, 120)
        diamond_r = random.uniform(0.5, 1.0)
        diamond_g = random.uniform(0.5, 1.0)
        diamond_b = random.uniform(0.5, 1.0)

    elif diamond_y < plate_y - plate_h // 2:
        game_over = True
        print(f"Game Over! Final score: {score}")

    glutPostRedisplay()

def keyboardfunc(key,x,y):
    global plate_x
    step = 20
    window_width = 800

    if key == GLUT_KEY_LEFT:
        plate_x-=step
        if plate_x - 75<0:
            plate_x=75
    elif key == GLUT_KEY_RIGHT:
        plate_x+=step
        if plate_x+75>window_width:
            if plate_x+75 > window_width:
                plate_x = window_width-75
    glutPostRedisplay()
def collision(diamond_x, diamond_y, diamond_width, diamond_height, catcher_x, catcher_y, catcher_width, catcher_height):
    
    diamond_left = diamond_x - diamond_width / 2
    diamond_right = diamond_x + diamond_width / 2
    diamond_bottom = diamond_y - diamond_height / 2
    diamond_top = diamond_y + diamond_height / 2

    
    catcher_left = catcher_x - catcher_width / 2
    catcher_right = catcher_x + catcher_width / 2
    catcher_bottom = catcher_y - catcher_height / 2
    catcher_top = catcher_y + catcher_height / 2

    
    if (diamond_right >= catcher_left and
        diamond_left <= catcher_right and
        diamond_top >= catcher_bottom and
        diamond_bottom <= catcher_top):
        return True
    else:
        return False

def is_inside_restart_button(x, y):
   
    btn_left = 50
    btn_right = 90
    btn_bottom = 550
    btn_top = 590
    
    
    window_height = 600
    y = window_height - y

    if btn_left <= x <= btn_right and btn_bottom <= y <= btn_top:
        return True
    return False
def is_inside_pause_button(x, y):
    btn_left = 385
    btn_right = 415
    btn_bottom = 550
    btn_top = 590
    window_height = 600
    y = window_height - y
    if btn_left <= x <= btn_right and btn_bottom <= y <= btn_top:
        return True
def is_inside_cross_button(x,y):
    btn_left = 740
    btn_right = 790
    btn_bottom = 550
    btn_top = 590
    window_height = 600
    y = window_height - y
    if btn_left <= x <= btn_right and btn_bottom <= y <= btn_top:
        return True
   
def restart():
   
    global diamond_x, diamond_y, diamond_velocity, plate_x, score, game_over, game_paused, last_frame_time

    diamond_x = random.randint(20,780)
    diamond_y = 580
    diamond_velocity = random.randint(80,120)
    plate_x = 400
    score = 0
    game_over = False
    game_paused = False
    last_frame_time = time.time()  

    print('Starting Over')
    glutPostRedisplay()


def mouse_click(button, state, x, y):
    global game_paused, game_over
    if button == GLUT_LEFT_BUTTON and state == GLUT_DOWN:
        if is_inside_restart_button(x, y):
            print("Starting Over")
            restart() 
        elif is_inside_pause_button(x, y):
            game_paused = not game_paused
            print("Game Paused" if game_paused else "Game Resumed")
            glutPostRedisplay()
        elif is_inside_cross_button(x, y):
            print(f"Goodbye! Your score was: {score}")
            glutLeaveMainLoop()
def init():
    glClearColor(0, 0, 0, 1)
    glPointSize(2.0)  
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(0, 800, 0, 600)

def main():
    glutInit(sys.argv)
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
    glutInitWindowSize(800, 600)  
    glutInitWindowPosition(100, 100)
    glutCreateWindow(b"Catch the Diamonds!")
    glutDisplayFunc(display)
    glutIdleFunc(diamond_dropping)
    glutSpecialFunc(keyboardfunc)
    glutMouseFunc(mouse_click)

    init()
    glutMainLoop()


main()