"""
Program: Project 2
Author: Henry Nguyen.
Description: TBD
"""
import sys
import time
from graphics import *
from helper_graphics import * 


def draw_menu(win):
    '''Creates and draws a menu of buttons.
    
    Args:
        win (GraphWin): The window where buttons will be drawn.
    
    Returns:
        list: a 2D list L, where L[i][0] is the i-th button (Rectangle object)
              and L[i][1] is text (Text object) shown on the button.
    '''
    invert_box = Rectangle(Point(50,70), Point(190, 90))
    invert_text = Text(Point(120, 80), "Invert the colors")
    invert_box.setFill(color_rgb(160, 160, 160))
    invert_box.draw(win)
    invert_text.draw(win)
    
    contrast_box = Rectangle(Point(40, 100), Point(200, 120))
    contrast_text = Text(Point(120, 110), "Increase the contrast")
    contrast_box.setFill(color_rgb(160, 160, 160))
    contrast_box.draw(win)
    contrast_text.draw(win)

    tile_box = Rectangle(Point(60, 130), Point(180, 150))
    tile_text = Text(Point(120, 140), "Tile the image")
    tile_box.setFill(color_rgb(160, 160, 160))
    tile_box.draw(win)
    tile_text.draw(win)

    exit_box = Rectangle(Point(100, 160), Point(140, 180))
    exit_text = Text(Point(120, 170), "Exit")
    exit_box.setFill(color_rgb(160, 160, 160))
    exit_box.draw(win)
    exit_text.draw(win)
                  

    buttons = [[invert_box, invert_text],
              [contrast_box, contrast_text],
              [tile_box, tile_text],
              [exit_box, exit_text]]
    return buttons
    



def wait_for_menu(win, buttons):
    '''Waits for a click, detects the clicked button and returns its index.
    
    Args:
        win (GraphWin): The window where the user would click.
        buttons (list): A 2D list, where buttons[i][0] is the i-th button (Rectangle object)
              and buttons[i][1] is text (Text object) shown on the button.
    
    Returns:
        int: a value between 0 and len(buttons)-1, indicating the 
             index of the button that was clicked.
    '''
    button = [i[0] for i in buttons]
    invert_ul = button[0].getP1()
    invert_lr = button[0].getP2()

    contrast_ul = button[1].getP1()
    contrast_lr = button[1].getP2()

    tile_ul = button[2].getP1()
    tile_lr = button[2].getP2()

    exit_ul = button[3].getP1()
    exit_lr = button[3].getP2()
    
    while True:
        mouse = win.getMouse()
        if invert_ul.getX() < mouse.getX() < invert_lr.getX() and \
           invert_ul.getY() < mouse.getY() < invert_lr.getY():
            invert_button = button[0]
            return button.index(invert_button)
        elif contrast_ul.getX() < mouse.getX() < contrast_lr.getX() and \
             contrast_ul.getY() < mouse.getY() < contrast_lr.getY():
            contrast_button = button[1]
            return button.index(contrast_button)
        elif tile_ul.getX() < mouse.getX() < tile_lr.getX() and \
             tile_ul.getY() < mouse.getY() < tile_lr.getY():
            tile_button = button[2]
            return button.index(tile_button)
        elif exit_ul.getX() < mouse.getX() < exit_lr.getX() and \
             exit_ul.getY() < mouse.getY() < exit_lr.getY():
            exit_button = button[-1]
            return button.index(exit_button)
        else:
            continue

def invert_colors(filename):
    for row in range(480):
        for column in range(480):
            r, g, b = filename.getPixel(row, column)
            invert_r = int(255 - r)
            invert_g = int(255 - g)
            invert_b = int(255 - b)
            filename.setPixel(row, column, color_rgb(invert_r, invert_g, invert_b))

    return filename

def increase_contrast(filename):
    MAX_R, MAX_G, MAX_B = 0, 0, 0
    MIN_R, MIN_G, MIN_B = 255, 255, 255
    for row in range(480):
        for column in range(480):
            r, g, b = filename.getPixel(row, column)

            if r > MAX_R:
                MAX_R = r
            if g > MAX_G:
                MAX_G = g
            if b > MAX_B:
                MAX_B = b

            if r < MIN_R:
                MIN_R = r
            if g < MIN_G:
                MIN_G = g
            if b < MIN_B:
                MIN_B = b

    MAX_R = MAX_R - 25
    MIN_R = MIN_R + 25

    MAX_G = MAX_G - 25
    MIN_G = MIN_G + 25

    MAX_B = MAX_B - 25
    MIN_B = MIN_B + 25
    
    for row in range(480):
        for column in range(480):
            r, g, b = filename.getPixel(row, column)

            r = normalize(r, MIN_R, MAX_R)
            g = normalize(g, MIN_G, MAX_G)
            b = normalize(b, MIN_B, MAX_B)

            filename.setPixel(row, column, color_rgb(r, g, b))

    return filename

def tile_image(filename):
    img_Width = filename.getWidth()
    img_Height = filename.getHeight()

    new_Width = int(img_Width / TILE_NUMBER)
    new_Height = int(img_Height / TILE_NUMBER)

    for tile_x in range(TILE_NUMBER):
        for tile_y in range(TILE_NUMBER):

            for row in range(new_Width):
                for col in range(new_Height):
                    r, g, b = filename.getPixel(row * TILE_NUMBER, col * TILE_NUMBER)
                    
                    filename.setPixel(row + (tile_x * new_Width), col + (tile_y * new_Height), color_rgb(r, g, b))
            
    return filename

def main():

    try:
        filename = input("Enter the name of an image to process: ")

        if ".gif" not in filename:
            raise TypeError("Not a valid image")
    except tk.TclError as e:
        print(e)
 
    win = GraphWin("Click to continue", 480, 480)
    file_image = Image(Point(240, 240), filename)
    file_image.draw(win)
    win.getMouse()
    
    buttons = draw_menu(win)
    
    index = wait_for_menu(win, buttons)
    if 0 <= index < 3:
        text = [i[1] for i in buttons]
        tmp = text[index].getText()
        text[index].setText("Processing...")
        if index == 0:
            invert_colors(file_image)
            text[index].setText(tmp)
        elif index == 1:
            increase_contrast(file_image)
            text[index].setText(tmp)
        elif index == 2:
            tile_image(file_image)
            text[index].setText(tmp)
    win.getMouse()
    win.close()
    
    
main()

