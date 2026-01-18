from tkinter import *
from tkinter import messagebox
from tkinter import simpledialog

window = Tk()
window.title("Study Organiser")
window.geometry("1000x500")
window.config(background="white")

#variables
goals = []
goals_list = None
time_left = 0
timer_running = False

#functions 
def add_goal():
    goal = goal_entry.get().strip()
    if goal:
        goals.append(goal)
        goals_list.insert(END,f"{goal}")
        goal_entry.delete(0,END)
def clear_goals():
    goals.clear()
    goals_list.delete(0,END)
def start_timer():
    global time_left, timer_running
    if len(goals)==0:
        messagebox.showwarning("No goals","Add at least one goal")
        return
    try:
        minutes = int(time_entry.get())
        if minutes <=0:
            messagebox.showerror("Error","Enter a positive number!")  
            return
        time_left = minutes * 60
        timer_label.config(text=f"{minutes:02d}:00")
        timer_running = True
        update_timer()
        start_button.config(state=DISABLED)
    except:
        messagebox.showerror("Error" ,"Please enter a valid number!")

def update_timer():
    global time_left, timer_running
    if timer_running and time_left > 0:
        minutes = time_left // 60
        seconds = time_left % 60
        timer_label.config(text=f"{minutes:02d}:{seconds:02d}")         
        if time_left <= 60:
            timer_label.config(fg="red")
        
        time_left -= 1
        window.after(1000, update_timer)
    
    elif time_left == 0 and timer_running:
        timer_label.config(text="TIME'S UP!", fg="green")
        timer_running = False
        start_button.config(state=NORMAL)
        completed = ask_completed_goals()
        messagebox.showinfo("Timer complete", f"You completed {completed} goals out of {len(goals)}\nTotal study time:{time_entry.get()}minutes")

def ask_completed_goals():
    if not goals:
        return 0
    completed = simpledialog.askinteger("GOALS COMPLETED",
                                        f"How many goals did you complete",
                                        minvalue=0,maxvalue=len(goals))
    if completed is None:
        return 0
    return completed
#title
Label(window,text="Study Time Organiser", font=("Arial",35,"bold"),fg="navy",
      bg="lightblue").pack(fill=X)

#time input
Label(window,text="Minutes:",font=("Arial",15)).pack()
time_entry = Entry(window,font=("Arial",25),width=10)
time_entry.pack(pady=5)
time_entry.insert(0,"25")

#timer_display
timer_label = Label(window,text="25:00",font=("Arial",35,"bold"))
timer_label.pack(pady=15)

#start button
start_button = Button(window,text="Start",font=("Arial",15,"bold"),bg="Green",fg="white",
       width=15, command=start_timer)
start_button.pack(pady=10)

#goals section
Label(window,text="Your goals:",font=("Arial",15,"bold")).pack(pady=20)

goal_frame = Frame(window,bg="#f0f8ff")
goal_frame.pack(pady=5)

goal_entry = Entry(goal_frame,font=("Arial",15),width=25)
goal_entry.pack(side=LEFT,padx=(0,10))
Button(goal_frame,text="ADD",bg="blue",fg="white",
       command=add_goal , width = 10).pack(side=RIGHT)
Button(goal_frame,text="DELETE",bg="red",fg="white",command=clear_goals, width = 10).pack(side=LEFT,padx=5)
#goals_list
goals_list=Listbox(window,font=("Arial",15),bg="white",height = 6)
goals_list.pack(pady=10, padx=40, fill=BOTH)

#footer
Label(window, text="Created by Abderrahman El Khouji",font=("Arial",10),
      fg="gray").pack(pady=20)

window.mainloop()
