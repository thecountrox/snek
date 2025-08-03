from snakeTypes import *

# from graphics import * # for debugging


# game tick speed is 2tps
def cls():
    print("\033[2J")


def updateSegment():
    pass


def clearBuffer():
    global BUFFER_CLEAR
    BUFFER = BUFFER_CLEAR.copy()


def drawBorder(W, H, char="#"):
    print(char * W)
    for _ in range(H - 2):
        print(char + " " * (W - 2) + char)
    print(char * W)


def clearScreen():
    global BUFFER_CLEAR, BUFFER
    sys.stdout.write("\x1b[2J\x1b[H")
    sys.stdout.flush()
    BUFFER = BUFFER_CLEAR.copy()


def makeEmptyFrameBuffer(W, H, emptyChar=" ") -> Tuple[Tuple[int, int], tFRAME]:
    # framebuffer consists of our "playable area", not the borders
    # borders will be added#at a later stage of the process
    fbHeight = H - 3  # top , bottom borders and cursor position
    fbWidth = W - 2  # left and right borders
    FRAME = [[emptyChar for _ in range(fbWidth)] for __ in range(fbHeight)]
    return (fbHeight, fbWidth), FRAME


def drawFrame(FRAME: tFRAME, borderChar="#") -> None:
    global BUFFER_CLEAR
    h, w = len(FRAME) + 2, len(FRAME[0]) + 2

    print(borderChar * w)

    for rowIdx in range(h - 2):
        tp = "".join(FRAME[rowIdx])
        print(f"{borderChar}{tp}{borderChar}")
    print(borderChar * w)


def drawPoint(X, Y, BUFFER, pointChar="*"):
    BUFFER[Y][X] = pointChar


def processInput(input: str, FRAME: tFRAME) -> None:
    pass


def drawSnake(BUFFER, snakeHead="0", snakeBody="o"):
    _x, _y = snakePositions[0]
    BUFFER[_x][_y] = snakeHead

    for x, y in snakePositions[1:]:
        BUFFER[x][y] = snakeBody


def isInvertedKeyInput(keyInput):
    return any(
        [
            DIRECTION == "UP" and keyInput == "s",
            DIRECTION == "DOWN" and keyInput == "w",
            DIRECTION == "LEFT" and keyInput == "d",
            DIRECTION == "RIGHT" and keyInput == "a",
        ]
    )


def handleInput(direction):
    global snakePositions

    movementMap = {
        "LEFT": (0, -1),
        "DOWN": (1, 0),
        "RIGHT": (0, 1),
        "UP": (-1, 0),
    }

    dy, dx = movementMap[direction]

    for idx in range(len(snakePositions)):
        point = snakePositions[idx]
        point[1] += dx
        point[0] += dy
        snakePositions[idx] = point


def game(BUFFER, keyInput: str):
    global snakePositions, DIRECTION

    # move left
    if keyInput and keyInput in "wasd" and not isInvertedKeyInput(keyInput):
        DIRECTION = DIRECTION_MAP[keyInput]
        handleInput(DIRECTION)
    elif keyInput == "q":
        return 1
    elif DIRECTION:
        handleInput(DIRECTION)

    drawSnake(BUFFER)


def main():
    global snakePositions, BUFFER_CLEAR, DIRECTION, DIRECTION_MAP

    WIDTH, HEIGHT = os.get_terminal_size().columns, os.get_terminal_size().lines
    HEIGHT -= 1  # for cursor
    DIRECTIONS = ["UP", "LEFT", "DOWN", "RIGHT"]
    DIRECTION_MAP = dict(zip(list("w.a.s.d".split(".")), list(DIRECTIONS)))
    DIRECTION = None

    (bufferWidth, bufferHeight), BUFFER = makeEmptyFrameBuffer(WIDTH, HEIGHT)
    (_, __), BUFFER_CLEAR = makeEmptyFrameBuffer(WIDTH, HEIGHT)

    snakePositions = [
        # y                 x
        [bufferWidth // 2, bufferHeight // 2],
        # [(bufferWidth//2), 1+ bufferHeight//2],
        # ((bufferWidth//2), 2+ bufferHeight//2),
        # ((bufferWidth//2), 3+ bufferHeight//2),
    ]
    quit = 0
    keyInput = ""
    while not quit:
        clearScreen()

        if msvcrt.kbhit():
            key = msvcrt.getch()
            try:
                keyInput = key.decode("utf-8")
            except UnicodeDecodeError:
                keyInput = repr(key)

        quit = game(BUFFER, keyInput)
        drawFrame(BUFFER)
        time.sleep(0.25)


# all of this is by reference

if __name__ == "__main__":
    import msvcrt
    import os
    import sys
    import time
    from copy import deepcopy
    from random import randint
    from typing import *

    main()

    # there are two ways to do this
    # 1) to store the entire game state inside an array and buffer everything to it before printing to console
    # 2) make checks while we are mindlessly printing our "border"
    # a sample check for printing out snake would be:
    # check if any parts of the snake (coordinates) match our current printing line
    # if yes then add that in before printing the other border
