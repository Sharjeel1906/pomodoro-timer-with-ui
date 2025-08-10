from tkinter import *
import math
# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
reps = 0
timer = None
# ---------------------------- TIMER RESET ------------------------------- # 
def reset():
    window.after_cancel(timer)
    canvas.itemconfigure(timer_text,text="00:00")
    top_label.config(text="TIMER")
    global reps
    reps = 0


# ---------------------------- TIMER MECHANISM ------------------------------- #

def start_timer():
    global reps
    reps+=1
    work_sec = WORK_MIN*60
    short_break_sec = SHORT_BREAK_MIN*60
    long_break_sec = LONG_BREAK_MIN*60
    #1ST 3 5 7 WORK MIN
    #2 4 6 SHORT
    # 8 LONG
    if reps%8==0:
        count_down(long_break_sec)
        top_label.config(text="BREAK",font=(FONT_NAME,20,"bold"),fg=YELLOW,bg=PINK )
    elif reps%2==0:

        count_down(short_break_sec)
        bottom_label.config(text="✓", fg=GREEN, bg=PINK, font=(FONT_NAME, 15, "bold"))
        top_label.config(text="BREAK", font=(FONT_NAME, 20, "bold"), fg=RED, bg=PINK)

    else:
        count_down(work_sec)
        top_label.config(text="WORK", font=(FONT_NAME, 20, "bold"), fg=GREEN, bg=PINK)
# ---------------------------- COUNTDOWN MECHANISM ------------------------------- #

def count_down(count):
    count_min = math.floor(count/60)
    count_sec = count%60

    if count_sec<10:
        count_sec = f"0{count_sec}"
    canvas.itemconfigure(timer_text,text=f"{count_min}:{count_sec}")
    if count>0:
        global timer
        timer = window.after(1000,count_down,count-1)
    else:
        start_timer()
# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("POMODORO")
window.config(padx=100,pady=50,bg=PINK)

top_label = Label(text="Timer",font=("Arial",20,"bold"),fg=GREEN,bg=PINK    )
top_label.grid(column =1,row=0 )

bottom_label = Label(text="",fg=GREEN,bg=PINK,font=(FONT_NAME,15,"bold"))
bottom_label.grid(column =1,row=3 )

left_button = Button(text="Start",command=start_timer)
left_button.grid(column =0,row=2 )

right_button = Button(text="Reset",command=reset)
right_button.grid(column =2,row= 2)

canvas = Canvas(height=224,width=200,bg=PINK,highlightthickness=0)
tomato_img = PhotoImage(file="tomato.png")
canvas.create_image(100,112,image=tomato_img)
timer_text = canvas.create_text(100,140,text="00:00",fill="white",font=(FONT_NAME,30,"bold"))
canvas.grid(column =1,row= 1 )




window.mainloop()