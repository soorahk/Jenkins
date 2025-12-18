import math
import pygame
import copy
import time
import sys
import os
import random
import pygame.gfxdraw
from pygame.locals import *

FPS = 120
Window_width = 540
Window_hight = 540
Text_hight = 20
Bubble_RADIUS = 20
Bubble_WIDTH = Bubble_RADIUS * 2
Bubble_LAYERS = 5
Bubble_ADJUST = 5
START_X = Window_width / 2
START_Y = Window_hight - 26
Array_WIDTH = 25
Array_HIGHT = 20

RIGHT = 'right'
LEFT = 'left'
blank = '.'

V_BLUE_COLOR = (51, 255, 255)
BLACK_COLOR = (0, 0, 0)
WHITE_COLOR = (255, 255, 255)
GREY_COLOR = (100, 100, 100)
BLUE_COLOR = (0, 0, 205)
RED_COLOR = (255, 0, 0)
WHITE_COLOR = (255, 255, 255)
PINK_COLOR = (255, 192, 203)
LIGHTPINK_COLOR = (255, 182, 193)
hotPINK_COLOR = (255, 105, 180)
deepPINK_COLOR = (255, 20, 147)
CYAN_COLOR = (0, 255, 255)
PEACOCKBLUE_COLOR = (0, 164, 180)
GRAPE_COLOR = (128, 49, 167)
AMBER_COLOR = (255, 198, 0)
COMIC_COLOR = (0, 174, 239)
LIGHTGRAY_COLOR = (217, 217, 214)
PEACH_COLOR = (255, 229, 180)
GREEN_COLOR = (0, 255, 0)
GRAY = (100, 100, 100)
WHITE_COLOR = (255, 255, 255)
CYAN_COLOR = (0, 255, 255)
BLACK_COLOR = (0, 0, 0)

bgcolor = V_BLUE_COLOR
clrlist = [GREY_COLOR, BLUE_COLOR, RED_COLOR, WHITE_COLOR, PINK_COLOR, PEACH_COLOR, hotPINK_COLOR, GREEN_COLOR,
           deepPINK_COLOR, PEACOCKBLUE_COLOR, GRAPE_COLOR, AMBER_COLOR, COMIC_COLOR, LIGHTGRAY_COLOR]


class Bubble(pygame.sprite.Sprite):
    def __init__(self, color, row=0, col=0):
        pygame.sprite.Sprite.__init__(self)

        self.rect = pygame.Rect(0, 0, 30, 30)
        self.rect.centerx = int(START_X)
        self.rect.centery = START_Y
        self.speed = 10
        self.color = color
        self.radius = Bubble_RADIUS
        self.angle = 0
        self.row = row
        self.col = col

    def update(self):

        if self.angle == 90:
            xmove = 0
            ymove = self.speed * -1
        elif self.angle < 90:
            xmove = self.xcalc(self.angle)
            ymove = self.ycalc(self.angle)
        elif self.angle > 90:
            xmove = self.xcalc(180 - self.angle) * -1
            ymove = self.ycalc(180 - self.angle)

        self.rect.x += int(xmove)
        self.rect.y += int(ymove)

    def draw(self):
        pygame.gfxdraw.filled_circle(
            dispsurf, self.rect.centerx, self.rect.centery, self.radius, self.color)
        pygame.gfxdraw.aacircle(
            dispsurf, self.rect.centerx, self.rect.centery, self.radius, GRAY)

    def xcalc(self, angle):
        radians = math.radians(angle)

        xmove = math.cos(radians)*(self.speed)
        return xmove

    def ycalc(self, angle):
        radians = math.radians(angle)

        ymove = math.sin(radians)*(self.speed) * -1
        return ymove


class Ary(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)

        self.angle = 90
        arrimg = pygame.image.load('Arrow.png')
        arrimg.convert_alpha()

        arrowRect = arrimg.get_rect()
        self.image = arrimg
        self.transformImage = self.image
        self.rect = arrowRect
        self.rect.centerx = int(START_X)
        self.rect.centery = START_Y

    def update(self, dir):

        if (dir == LEFT and self.angle < 180):
            self.angle += 2
        elif (dir == RIGHT and self.angle > 0):
            self.angle -= 2

        self.transformImage = pygame.transform.rotate(self.image, self.angle)
        self.rect = self.transformImage.get_rect()
        self.rect.centerx = int(START_X)
        self.rect.centery = START_Y

    def draw(self):
        dispsurf.blit(self.transformImage, self.rect)


class Score(object):
    def __init__(self):
        self.total = 0
        self.font = pygame.font.SysFont('merlin', 35)
        self.render = self.font.render(
            'Score: ' + str(self.total), True, BLACK_COLOR, WHITE_COLOR)
        self.rect = self.render.get_rect()
        self.rect.left = 5
        self.rect.bottom = Window_hight - 5

    def update(self, dellst):
        self.total += ((len(dellst)) * 10)
        self.render = self.font.render(
            'Score: ' + str(self.total), True, BLACK_COLOR, WHITE_COLOR)

    def draw(self):
        dispsurf.blit(self.render, self.rect)


def main():

    global fpsclock, dispsurf, disprect, mainfont
    pygame.init()

    fpsclock = pygame.time.Clock()
    pygame.display.set_caption('Bubble Shooter')
    mainfont = pygame.font.SysFont('COMIC_COLOR Sans MS', Text_hight)
    dispsurf, disprect = makeDisplay()

    while True:
        score, winorlose = rngame()
        endScreen(score, winorlose)


def rngame():
    musclist = ['Whatever_It _Takes_OGG.ogg', 'bgmusic.ogg', 'Goofy_Theme.ogg']
    pygame.mixer.music.load(musclist[0])
    pygame.mixer.music.play()
    track = 0
    gameclrlist = copy.deepcopy(clrlist)
    dir = None
    launchbb = False
    newbb = None

    arrow = Ary()
    bbarr = mkeblkbrd()
    setbb(bbarr, gameclrlist)

    nxtbb = Bubble(gameclrlist[0])
    nxtbb.rect.right = Window_width - 5
    nxtbb.rect.bottom = Window_hight - 5

    score = Score()

    while True:
        dispsurf.fill(bgcolor)

        for event in pygame.event.get():
            if event.type == QUIT:
                terminate()

            elif event.type == KEYDOWN:
                if (event.key == K_LEFT):
                    dir = LEFT
                elif (event.key == K_RIGHT):
                    dir = RIGHT

            elif event.type == KEYUP:
                dir = None
                if event.key == K_SPACE:
                    launchbb = True
                elif event.key == K_ESCAPE:
                    terminate()

        if launchbb == True:
            if newbb == None:
                newbb = Bubble(nxtbb.color)
                newbb.angle = arrow.angle

            newbb.update()
            newbb.draw()

            if newbb.rect.right >= Window_width - 5:
                newbb.angle = 180 - newbb.angle
            elif newbb.rect.left <= 5:
                newbb.angle = 180 - newbb.angle
            launchbb, newbb, score = stbb(bbarr, newbb, launchbb, score)

            fbblist = []
            for row in range(len(bbarr)):
                for col in range(len(bbarr[0])):
                    if bbarr[row][col] != blank:
                        fbblist.append(bbarr[row][col])
                        if bbarr[row][col].rect.bottom > (Window_hight - arrow.rect.height - 10):
                            return score.total, 'lose'

            if len(fbblist) < 1:
                return score.total, 'win'
            gameclrlist = updtclrlist(bbarr)
            random.shuffle(gameclrlist)
            if launchbb == False:

                nxtbb = Bubble(gameclrlist[0])
                nxtbb.rect.right = Window_width - 5
                nxtbb.rect.bottom = Window_hight - 5

        nxtbb.draw()
        if launchbb == True:
            covnxtbb()

        arrow.update(dir)
        arrow.draw()

        setarrpos(bbarr)
        drawbbary(bbarr)

        score.draw()

        if pygame.mixer.music.get_busy() == False:
            if track == len(musclist) - 1:
                track = 0
            else:
                track += 1

            pygame.mixer.music.load(musclist[track])
            pygame.mixer.music.play()

        pygame.display.update()
        fpsclock.tick(FPS)


def mkeblkbrd():
    array = []

    for row in range(Array_HIGHT):
        col = []
        for i in range(Array_WIDTH):
            col.append(blank)
        array.append(col)

    return array


def setbb(array, gameclrlist):
    for row in range(Bubble_LAYERS):
        for col in range(len(array[row])):
            random.shuffle(gameclrlist)
            newbb = Bubble(gameclrlist[0], row, col)
            array[row][col] = newbb

    setarrpos(array)


def setarrpos(array):
    for row in range(Array_HIGHT):
        for col in range(len(array[row])):
            if array[row][col] != blank:
                array[row][col].rect.x = (Bubble_WIDTH * col) + 5
                array[row][col].rect.y = (Bubble_WIDTH * row) + 5

    for row in range(1, Array_HIGHT, 2):
        for col in range(len(array[row])):
            if array[row][col] != blank:
                array[row][col].rect.x += Bubble_RADIUS

    for row in range(1, Array_HIGHT):
        for col in range(len(array[row])):
            if array[row][col] != blank:
                array[row][col].rect.y -= (Bubble_ADJUST * row)

    delextrbb(array)


def delextrbb(array):
    for row in range(Array_HIGHT):
        for col in range(len(array[row])):
            if array[row][col] != blank:
                if array[row][col].rect.right > Window_width:
                    array[row][col] = blank


def updtclrlist(bbarr):
    newColorList = []
    for row in range(len(bbarr)):
        for col in range(len(bbarr[0])):
            if bbarr[row][col] != blank:
                newColorList.append(bbarr[row][col].color)

    colorSet = set(newColorList)

    if len(colorSet) < 1:
        colorList = []
        colorList.append(WHITE_COLOR)
        return colorList
    else:

        return list(colorSet)


def chkfflotrs(bbarr):
    bubbleList = [col for col in range(len(bbarr[0]))
                  if bbarr[0][col] != blank]

    newbbList = []

    for i in range(len(bubbleList)):
        if i == 0:
            newbbList.append(bubbleList[i])
        elif bubbleList[i] > bubbleList[i - 1] + 1:
            newbbList.append(bubbleList[i])

    cpyofbrd = copy.deepcopy(bbarr)

    for row in range(len(bbarr)):
        for col in range(len(bbarr[0])):
            bbarr[row][col] = blank

    for col in newbbList:
        popflotrs(bbarr, cpyofbrd, col)


def popflotrs(bbarr, cpyofbrd, col, row=0):
    if (row < 0 or row > (len(bbarr)-1)
            or col < 0 or col > (len(bbarr[0])-1)):
        return
    elif cpyofbrd[row][col] == blank:
        return
    elif bbarr[row][col] == cpyofbrd[row][col]:
        return
    bbarr[row][col] = cpyofbrd[row][col]
    if(row == 0):
        popflotrs(bbarr, cpyofbrd, col + 1, row)
        popflotrs(bbarr, cpyofbrd, col - 1, row)
        popflotrs(bbarr, cpyofbrd, col, row + 1)
        popflotrs(bbarr, cpyofbrd, col - 1, row + 1)
    elif(row % 2 == 0):
        popflotrs(bbarr, cpyofbrd, col + 1, row)
        popflotrs(bbarr, cpyofbrd, col - 1, row)
        popflotrs(bbarr, cpyofbrd, col, row + 1)
        popflotrs(bbarr, cpyofbrd, col - 1, row + 1)
        popflotrs(bbarr, cpyofbrd, col, row - 1)
        popflotrs(bbarr, cpyofbrd, col - 1, row - 1)
    else:
        popflotrs(bbarr, cpyofbrd, col + 1, row)
        popflotrs(bbarr, cpyofbrd, col - 1, row)
        popflotrs(bbarr, cpyofbrd, col, row + 1)
        popflotrs(bbarr, cpyofbrd, col + 1, row + 1)
        popflotrs(bbarr, cpyofbrd, col, row - 1)
        popflotrs(bbarr, cpyofbrd, col + 1, row - 1)


def stbb(bbarr, newbb, launchbb, score):
    dellst = []
    popSound = pygame.mixer.Sound('popcork.ogg')

    for row in range(len(bbarr)):
        for col in range(len(bbarr[row])):

            if (bbarr[row][col] != blank and newbb != None):
                if (pygame.sprite.collide_rect(newbb, bbarr[row][col])) or newbb.rect.top < 0:
                    if newbb.rect.top < 0:
                        newRow, newcol = addbbtotop(bbarr, newbb)

                    elif newbb.rect.centery >= bbarr[row][col].rect.centery:

                        if newbb.rect.centerx >= bbarr[row][col].rect.centerx:
                            if row == 0 or (row) % 2 == 0:
                                newRow = row + 1
                                newcol = col
                                if bbarr[newRow][newcol] != blank:
                                    newRow = newRow - 1
                                bbarr[newRow][newcol] = copy.copy(newbb)
                                bbarr[newRow][newcol].row = newRow
                                bbarr[newRow][newcol].col = newcol

                            else:
                                newRow = row + 1
                                newcol = col + 1
                                if bbarr[newRow][newcol] != blank:
                                    newRow = newRow - 1
                                bbarr[newRow][newcol] = copy.copy(newbb)
                                bbarr[newRow][newcol].row = newRow
                                bbarr[newRow][newcol].col = newcol

                        elif newbb.rect.centerx < bbarr[row][col].rect.centerx:
                            if row == 0 or row % 2 == 0:
                                newRow = row + 1
                                newcol = col - 1
                                if newcol < 0:
                                    newcol = 0
                                if bbarr[newRow][newcol] != blank:
                                    newRow = newRow - 1
                                bbarr[newRow][newcol] = copy.copy(newbb)
                                bbarr[newRow][newcol].row = newRow
                                bbarr[newRow][newcol].col = newcol
                            else:
                                newRow = row + 1
                                newcol = col
                                if bbarr[newRow][newcol] != blank:
                                    newRow = newRow - 1
                                bbarr[newRow][newcol] = copy.copy(newbb)
                                bbarr[newRow][newcol].row = newRow
                                bbarr[newRow][newcol].col = newcol

                    elif(newbb.rect.centery < bbarr[row][col].rect.centery):
                        if(newbb.rect.centerx >= bbarr[row][col].rect.centerx):
                            if(row == 0 or row % 2 == 0):
                                newRow = row - 1
                                newcol = col
                                if(bbarr[newRow][newcol] != blank):
                                    newRow = newRow + 1
                                bbarr[newRow][newcol] = copy.copy(newbb)
                                bbarr[newRow][newcol].row = newRow
                                bbarr[newRow][newcol].col = newcol
                            else:
                                newRow = row - 1
                                newcol = col + 1
                                if bbarr[newRow][newcol] != blank:
                                    newRow = newRow + 1
                                bbarr[newRow][newcol] = copy.copy(newbb)
                                bbarr[newRow][newcol].row = newRow
                                bbarr[newRow][newcol].col = newcol

                        elif newbb.rect.centerx <= bbarr[row][col].rect.centerx:
                            if(row == 0 or row % 2 == 0):
                                newRow = row - 1
                                newcol = col - 1
                                if(bbarr[newRow][newcol] != blank):
                                    newRow = newRow + 1
                                bbarr[newRow][newcol] = copy.copy(newbb)
                                bbarr[newRow][newcol].row = newRow
                                bbarr[newRow][newcol].col = newcol

                            else:
                                newRow = row - 1
                                newcol = col
                                if(bbarr[newRow][newcol] != blank):
                                    newRow = newRow + 1
                                bbarr[newRow][newcol] = copy.copy(newbb)
                                bbarr[newRow][newcol].row = newRow
                                bbarr[newRow][newcol].col = newcol

                    popbb(bbarr, newRow, newcol, newbb.color, dellst)

                    if(len(dellst) >= 3):
                        for pos in dellst:
                            popSound.play()
                            row = pos[0]
                            col = pos[1]
                            bbarr[row][col] = blank
                        chkfflotrs(bbarr)

                        score.update(dellst)

                    launchbb = False
                    newbb = None

    return launchbb, newbb, score


def addbbtotop(bbarr, bubble):
    posx = bubble.rect.centerx
    leftSidex = posx-Bubble_RADIUS
    coldiv = math.modf(float(leftSidex)/float(Bubble_WIDTH))
    col = int(coldiv[1])
    if (coldiv[0] < 0.5):
        bbarr[0][col] = copy.copy(bubble)
    else:
        col += 1
        bbarr[0][col] = copy.copy(bubble)
    row = 0
    return row, col


def popbb(bbarr, row, col, color, dellst):
    if(row < 0 or col < 0 or row > (len(bbarr)-1) or col > (len(bbarr[0])-1)):
        return
    elif (bbarr[row][col] == blank):
        return
    elif(bbarr[row][col].color != color):
        return
    for bubble in dellst:
        if(bbarr[bubble[0]][bubble[1]] == bbarr[row][col]):
            return
    dellst.append((row, col))
    if(row == 0):
        popbb(bbarr, row, col-1, color, dellst)
        popbb(bbarr, row, col+1, color, dellst)
        popbb(bbarr, row+1, col, color, dellst)
        popbb(bbarr, row+1, col-1, color, dellst)
    elif(row % 2 == 0):
        popbb(bbarr, row + 1, col, color, dellst)
        popbb(bbarr, row + 1, col-1, color, dellst)
        popbb(bbarr, row - 1, col, color, dellst)
        popbb(bbarr, row - 1, col - 1, color, dellst)
        popbb(bbarr, row, col+1, color, dellst)
        popbb(bbarr, row, col-1, color, dellst)

    else:
        popbb(bbarr, row - 1, col, color, dellst)
        popbb(bbarr, row - 1, col + 1, color, dellst)
        popbb(bbarr, row + 1, col, color, dellst)
        popbb(bbarr, row + 1, col + 1, color, dellst)
        popbb(bbarr, row, col + 1, color, dellst)
        popbb(bbarr, row, col - 1, color, dellst)


def drawbbary(array):
    for row in range(Array_HIGHT):
        for col in range(len(array[row])):
            if(array[row][col] != blank):
                array[row][col].draw()


def makeDisplay():
    dispsurf = pygame.display.set_mode((Window_width, Window_hight))
    disprect = dispsurf.get_rect()
    dispsurf.fill(bgcolor)
    dispsurf.convert()
    pygame.display.update()

    return dispsurf, disprect


def terminate():
    pygame.quit()
    sys.exit()


def covnxtbb():
    WHITE_COLORRect = pygame.Rect(0, 0, Bubble_WIDTH, Bubble_WIDTH)
    WHITE_COLORRect.bottom = Window_hight
    WHITE_COLORRect.right = Window_width
    pygame.draw.rect(dispsurf, bgcolor, WHITE_COLORRect)


def endScreen(score, winorlose):
    endFont = pygame.font.SysFont('merlin', 50)
    endMessage1 = endFont.render('You ' + winorlose + '! Hey Your ScoRED_COLOR  ' + str(
        score) + '. Press Enter to Play Again.', True, BLACK_COLOR, bgcolor)
    endMessage1Rect = endMessage1.get_rect()
    endMessage1Rect.center = disprect.center

    dispsurf.fill(bgcolor)
    dispsurf.blit(endMessage1, endMessage1Rect)
    pygame.display.update()

    while True:
        for event in pygame.event.get():
            if(event.type == QUIT):
                terminate()
            elif(event.type == KEYUP):
                if(event.key == K_RETURN):
                    return
                elif(event.key == K_ESCAPE):
                    terminate()


if __name__ == '__main__':
    main()
