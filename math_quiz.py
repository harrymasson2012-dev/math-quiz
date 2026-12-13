import pgzrun
import time

WIDTH = 800
HEIGHT = 500
TITLE = "quiz master"

QuestionFile = ("math_questions.txt")

marquee_box = Rect(25,0,WIDTH,70)

timer_box = Rect(665,80,110,100)

question_box = Rect(25,80,625,100)

answer_box1 = Rect(25,200,350,125)
answer_box2 = Rect(25,350,350,125)
answer_box3 = Rect(425,200,350,125)
answer_box4 = Rect(425,350,350,125)


is_game_over = False

all_questions = []
questions_count = 0

time_left = 8

answer_boxs = [answer_box1,answer_box2,answer_box3,answer_box4]
score = 0

message = "welcome to the math quiz"

def draw():
    screen.fill("black")
    screen.draw.filled_rect(marquee_box,"white")
    screen.draw.filled_rect(timer_box,"green")
    screen.draw.filled_rect(question_box,"white")
    screen.draw.filled_rect(answer_box1,"blue")
    screen.draw.filled_rect(answer_box2,"blue")
    screen.draw.filled_rect(answer_box3,"blue")
    screen.draw.filled_rect(answer_box4,"blue")
    
    screen.draw.textbox(message,marquee_box,color = "black")
    screen.draw.textbox(message,marquee_box,color = "black")
    screen.draw.textbox(next_question[0],question_box,color = "black")
    screen.draw.textbox(next_question[1],answer_box1,color = "black")
    screen.draw.textbox(next_question[2],answer_box2,color = "black")
    screen.draw.textbox(next_question[3],answer_box3,color = "black")
    screen.draw.textbox(next_question[4],answer_box4,color = "black")
    screen.draw.textbox(str(time_left),timer_box,color = "black")
    screen.draw.textbox(str(time_left),timer_box,color = "black")

def update():
    marquee_box.x+=-1

def ReadQuestionFile():
    global all_questions,questions_count
    with open(QuestionFile,"r") as qfile:
            for i in qfile:
                 all_questions.append(i)
                 questions_count +=1
    print(all_questions)
ReadQuestionFile()               
             

def readnextquestion():

    return all_questions.pop(0).split(",")
                         


next_question = readnextquestion()               


def game_over():
    global next_question, time_left, is_game_over
    next_question = ["score = {}/6".format(int(score)),"-","-","-","-",2]
    time_left = 0
    is_game_over = True

def on_mouse_down(pos):
    index = 1
    for i in answer_boxs:
        if i.collidepoint(pos):
            if index is int(next_question[5]):
                correct_answer()
            else:
                game_over()
        index+=1
    # if skip_box.collidepoint(pos):
    #     skip_question()

def correct_answer():
    global next_question, time_left, score
    if all_questions:
        next_question = readnextquestion()   
        time_left = 5
    else:
        game_over()
    score+=1

def skip_question():
    global next_question, time_left, score
    if all_questions and not is_game_over:
        next_question = readnextquestion()   
        time_left = 5
    else:
        game_over()







def updatetimeleft():
    global time_left
    if time_left>0:
        time_left = time_left-1
    else:
        game_over()

clock.schedule_interval(updatetimeleft,1)




pgzrun.go()