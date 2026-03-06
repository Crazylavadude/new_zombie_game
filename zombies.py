import turtle
import random

wn = turtle.Screen()
wn.setup(702,447)
wn.bgpic("road.gif")
wn.addshape("zambie.gif")
#enemies
active_enemies = []
math_equation = []
math_answer = []
unactive_enemies = []

#equations
font_setup = ("Arial", 20, "normal")
options = ["+", "-", "*"]

#user
current_answer = ""

#timer
timer = 10 #1000 is a second
def give_equation():
    first_num = random.randint(1,9)
    second_num = random.randint(1,9)
    this_choice = random.choice(options)
    if(this_choice == "+"):
        math_equation.append((str)(first_num) + " + " + (str)(second_num))
        math_answer.append(first_num + second_num)
    elif(this_choice == "-"):
        math_equation.append((str)(first_num) + " - " + (str)(second_num))
        math_answer.append(first_num - second_num)
    elif(this_choice == "*"):
        math_equation.append((str)(first_num) + " * " + (str)(second_num))
        math_answer.append(first_num * second_num)



def spawn_enemy():
    new_enemy = turtle.Turtle()
    new_enemy.up()
    new_enemy.shape("zambie.gif")
    new_enemy.write(" ", font=font_setup)
    new_enemy.speed(0)
    new_enemy.goto(random.randint(-200,200), 200)
    active_enemies.append(new_enemy)
    give_equation()

def respawn_enemy():
    unactive_enemies[0].goto(random.randint(-200,200), 200)
    unactive_enemies[0].showturtle()
    active_enemies.append(unactive_enemies[0])
    give_equation()
    unactive_enemies.remove(unactive_enemies[0])

def enemy_turn():
    if(len(active_enemies) + len(unactive_enemies) < 5):
        spawn_enemy()
    elif(len(active_enemies) < 5):
        respawn_enemy()
    i = 0
    for enemy in active_enemies:
        global current_answer
        enemy.clear()
        enemy.color("red")
        enemy.write(math_equation[i], font = font_setup)
        enemy.goto(enemy.xcor(), enemy.ycor()-10)

        if((str)(math_answer[i]) == current_answer):
            print(i)
            active_enemies.remove(enemy)
            unactive_enemies.append(enemy)
            math_equation.remove(math_equation[i])
            math_answer.remove(math_answer[i])
            enemy.hideturtle()
            enemy.clear()
            current_answer = ""
            i = i -1
        i = i + 1

def add_key_1():
    global current_answer
    if(current_answer == None):
        current_answer = "1"
    else:
        current_answer = (str)(current_answer) + "1"

def add_key_2():
    global current_answer
    if(current_answer == None):
        current_answer = "2"
    else:
        current_answer = (str)(current_answer) + "2"

def add_key_0():
    global current_answer
    if(current_answer == None):
        current_answer = "0"
    else:
        current_answer = (str)(current_answer) + "0"

def add_key_3():
    global current_answer
    if(current_answer == None):
        current_answer = "3"
    else:
        current_answer = (str)(current_answer) + "3"

def add_key_4():
    global current_answer
    if(current_answer == None):
        current_answer = "4"
    else:
        current_answer = (str)(current_answer) + "4"

def add_key_5():
    global current_answer
    if(current_answer == None):
        current_answer = "5"
    else:
        current_answer = (str)(current_answer) + "5"

def add_key_6():
    global current_answer
    if(current_answer == None):
        current_answer = "6"
    else:
        current_answer = (str)(current_answer) + "6"

def add_key_7():
    global current_answer
    if(current_answer == None):
        current_answer = "7"
    else:
        current_answer = (str)(current_answer) + "7"

def add_key_8():
    global current_answer
    if(current_answer == None):
        current_answer = "8"
    else:
        current_answer = (str)(current_answer) + "8"

def add_key_9():
    global current_answer
    if(current_answer == None):
        current_answer = "9"
    else:
        current_answer = (str)(current_answer) + "9"

def add_key_neg():
    global current_answer
    if(current_answer == None):
        current_answer = "-"
    else:
        current_answer = (str)(current_answer) + "-"

def remove_key():
    global current_answer
    if(len(current_answer) > 0):
        length = len(current_answer) -1
        current_answer = current_answer[0:length]

def turn():
    global current_answer
    enemy_turn()
    wn.ontimer(turn, timer)
    print(current_answer)

wn.onkeypress(add_key_0, "0")
wn.onkeypress(add_key_1, "1")
wn.onkeypress(add_key_2, "2")
wn.onkeypress(add_key_3, "3")
wn.onkeypress(add_key_4, "4")
wn.onkeypress(add_key_5, "5")
wn.onkeypress(add_key_6, "6")
wn.onkeypress(add_key_7, "7")
wn.onkeypress(add_key_8, "8")
wn.onkeypress(add_key_9, "9")
wn.onkeypress(add_key_neg, "-")
wn.onkeypress(remove_key, "BackSpace")
wn.ontimer(turn, timer)
wn.listen()
wn.mainloop()