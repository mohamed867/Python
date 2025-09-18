# Import Necessary Modules To Project

import random 
import curses


# Setup Window

curses.initscr()
win = curses.newwin(20, 60, 0, 0)
win.keypad(1)
curses.noecho()
curses.curs_set(0)
win.border(0)
win.nodelay(1) # -1


# snake and food 

snake = [(4, 10), (4, 9), (4,8)]

food = (10, 20)
win.addch(food[0], food[1], "#")


score = 0 
ESC = 27
key = curses.KEY_RIGHT

# Game Logic
while key != ESC:
    win.addstr(0, 2, " Score " + str(score) + " ")
    win.timeout(150 - (len(snake)) // 5 + len(snake)//10 % 120) # Increase Speed 

    prev_key = key
    event = win.getch()
    key = event if event != -1 else prev_key

    if key not in [curses.KEY_LEFT, curses.KEY_RIGHT, curses.KEY_UP, curses.KEY_DOWN, ESC]:

        key = prev_key

    # calculate the next coordinates
    
    y = snake[0][0]
    x = snake[0][1]

    if key == curses.KEY_DOWN:
        y += 1
    if key == curses.KEY_UP:
        y -= 1
    if key == curses.KEY_LEFT:
        x -= 1
    if key == curses.KEY_RIGHT:
        x += 1
    
    snake.insert(0, (y, x))

    # check if snake hits the border or hit itself

    if snake[0][0] in [0, 20] or snake[0][1] in [0, 60] or snake[0] in snake[1:]:
        # curses.endwin()
        # quit()
        break

    if snake[0] == food:
        # snake eat food 
        score += 1
        food = None
        while food is None:
            new_food = (random.randint(1, 18), random.randint(1, 58))
            # if food in snake :
            #     food = None
            food = new_food if new_food not in snake else None


        win.addch(food[0], food[1], "#")
    else:
        # move snake 

        tail = snake.pop() 
        win.addch(tail[0], tail[1], " ")

    win.addch(snake[0][0], snake[0][1], "*")

# curses.endwin()
print(f"Final Score Is {score}")

print("Game Over!")