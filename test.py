from tkinter import *
from tkinter import messagebox

# ===== CREATE WINDOW =====
window = Tk()
window.title("FocusFlow - Smart Study Timer")
window.geometry("500x600")
window.config(bg="#f0f8ff")

# ===== SIMPLE VARIABLES =====
goals = []
completed_history = []
time_left = 0
is_timer_running = False
current_screen = "home"  # Track which screen is active

# ===== HOME SCREEN =====
def show_home():
    global current_screen
    current_screen = "home"
    
    # Clear everything
    for widget in window.winfo_children():
        widget.destroy()
    
    # Title
    Label(window, text="⏱️ Study Timer", font=("Arial", 26, "bold"), 
          bg="#f0f8ff", fg="#2c3e50").pack(pady=20)
    
    # Time input
    Label(window, text="Study Time (minutes):", font=("Arial", 12), 
          bg="#f0f8ff").pack()
    
    time_entry = Entry(window, font=("Arial", 14), width=10, justify='center')
    time_entry.pack(pady=5)
    time_entry.insert(0, "25")
    
    # Timer display
    global timer_label
    timer_label = Label(window, text="25:00", font=("Arial", 40, "bold"), 
                       bg="#f0f8ff", fg="#3498db")
    timer_label.pack(pady=15)
    
    # Start button
    Button(window, text="▶ START SESSION", font=("Arial", 13, "bold"), 
           bg="#27ae60", fg="white", padx=30, pady=12,
           command=lambda: start_timer(time_entry)).pack(pady=10)
    
    # Goals section
    Label(window, text="📝 Your Goals:", font=("Arial", 14, "bold"), 
          bg="#f0f8ff").pack(pady=15)
    
    # Goal input
    goal_frame = Frame(window, bg="#f0f8ff")
    goal_frame.pack(pady=5)
    
    goal_entry = Entry(goal_frame, font=("Arial", 11), width=30)
    goal_entry.pack(side=LEFT, padx=(0, 10))
    
    Button(goal_frame, text="Add Goal", bg="#3498db", fg="white", padx=15,
           command=lambda: add_goal(goal_entry)).pack(side=RIGHT)
    
    # Goals list
    global goals_list
    goals_list = Listbox(window, font=("Arial", 11), height=5, bg="white")
    goals_list.pack(pady=10, padx=40, fill=BOTH)
    
    # History button
    if completed_history:
        Button(window, text=f"📊 View History ({len(completed_history)} sessions)", 
               font=("Arial", 10), bg="#95a5a6", fg="white", padx=15, pady=6,
               command=show_history).pack(pady=15)
    
    # Footer
    Label(window, text="Simple • Focus • Achieve", font=("Arial", 9), 
          bg="#f0f8ff", fg="#7f8c8d").pack(pady=10)

def add_goal(entry):
    goal = entry.get().strip()
    if goal:
        goals.append(goal)
        goals_list.insert(END, f"• {goal}")
        entry.delete(0, END)

# ===== START TIMER =====
def start_timer(entry):
    global time_left, current_screen
    try:
        minutes = int(entry.get())
        time_left = minutes * 60
        
        if minutes <= 0:
            messagebox.showerror("Error", "Enter positive number")
            return
        
        if not goals:
            messagebox.showwarning("Warning", "Add some goals first!")
            return
        
        show_timer_screen()
        
    except:
        messagebox.showerror("Error", "Enter valid number")

# ===== TIMER SCREEN =====
def show_timer_screen():
    global current_screen, is_timer_running
    current_screen = "timer"
    is_timer_running = True
    
    for widget in window.winfo_children():
        widget.destroy()
    
    # Title
    Label(window, text="⏳ Focus Time!", font=("Arial", 22, "bold"), 
          bg="#f0f8ff", fg="#2c3e50").pack(pady=20)
    
    # Timer display
    global timer_display
    timer_display = Label(window, text="25:00", font=("Arial", 50, "bold"), 
                         bg="#f0f8ff", fg="#3498db")
    timer_display.pack(pady=20)
    
    # Goals reminder
    Label(window, text="Your goals for this session:", font=("Arial", 12, "bold"), 
          bg="#f0f8ff").pack(pady=10)
    
    for goal in goals:
        Label(window, text=f"• {goal}", font=("Arial", 11), bg="#f0f8ff").pack()
    
    # Stop button
    Button(window, text="⏹ STOP & SAVE", font=("Arial", 13, "bold"), 
           bg="#e74c3c", fg="white", padx=30, pady=12,
           command=stop_timer_manual).pack(pady=40)
    
    # Start countdown
    update_timer()

def update_timer():
    global time_left, is_timer_running, current_screen
    
    # Only update if we're still on timer screen
    if current_screen != "timer" or not is_timer_running:
        return
    
    if time_left > 0:
        minutes = time_left // 60
        seconds = time_left % 60
        
        # Update display
        timer_display.config(text=f"{minutes:02d}:{seconds:02d}")
        
        # Color changes
        if time_left <= 300:  # 5 minutes
            timer_display.config(fg="#e74c3c")
        elif time_left <= 600:  # 10 minutes
            timer_display.config(fg="#f39c12")
        
        time_left -= 1
        window.after(1000, update_timer)
    else:
        # Timer finished naturally
        if current_screen == "timer":  # Check we're still on timer screen
            timer_display.config(text="TIME'S UP!", fg="#27ae60")
            is_timer_running = False
            window.after(1000, show_results)  # Wait 1 second then show results

def stop_timer_manual():
    global is_timer_running
    is_timer_running = False
    show_results()

# ===== RESULTS SCREEN =====
def show_results():
    global current_screen
    current_screen = "results"
    
    results_win = Toplevel(window)
    results_win.title("Results")
    results_win.geometry("400x450")
    results_win.config(bg="white")
    
    # Title
    Label(results_win, text="📊 Session Complete!", font=("Arial", 18, "bold"), 
          bg="white").pack(pady=20)
    
    Label(results_win, text="What did you complete?", font=("Arial", 12), 
          bg="white", fg="#7f8c8d").pack()
    
    # Checkboxes
    completed_vars = []
    for goal in goals:
        var = BooleanVar()
        Checkbutton(results_win, text=goal, variable=var, 
                   font=("Arial", 11), bg="white").pack(anchor='w', padx=60, pady=4)
        completed_vars.append(var)
    
    def save_results():
        completed = []
        for i, goal in enumerate(goals):
            if completed_vars[i].get():
                completed.append(goal)
        
        # Save in memory
        session_info = {
            "goals": goals.copy(),
            "completed": completed,
            "total": len(goals)
        }
        completed_history.append(session_info)
        
        # Show message
        msg = f"You completed {len(completed)} of {len(goals)} goals!\n"
        if completed:
            msg += "\nGreat job on:\n"
            for goal in completed:
                msg += f"✓ {goal}\n"
        
        messagebox.showinfo("Saved!", msg)
        
        # Close and reset
        results_win.destroy()
        reset_app()
    
    Button(results_win, text="💾 SAVE & NEW SESSION", font=("Arial", 12, "bold"), 
           bg="#27ae60", fg="white", padx=20, pady=10,
           command=save_results).pack(pady=20)

# ===== HISTORY VIEW =====
def show_history():
    hist_win = Toplevel(window)
    hist_win.title("Your History")
    hist_win.geometry("450x350")
    hist_win.config(bg="white")
    
    Label(hist_win, text="📋 Session History", font=("Arial", 18, "bold"), 
          bg="white").pack(pady=20)
    
    # Create text widget
    text = Text(hist_win, font=("Arial", 10), height=15, width=50, 
                bg="#f8f9fa", wrap=WORD)
    text.pack(pady=10, padx=20)
    
    # Add history
    if not completed_history:
        text.insert(END, "No sessions completed yet!")
    else:
        for i, session in enumerate(completed_history):
            text.insert(END, f"Session {i+1}:\n")
            completed = len(session["completed"])
            total = session["total"]
            text.insert(END, f"  Completed: {completed}/{total} goals\n")
            if session["completed"]:
                text.insert(END, "  ✓ " + "\n  ✓ ".join(session["completed"]) + "\n")
            text.insert(END, "-"*30 + "\n")
    
    text.config(state=DISABLED)

# ===== RESET APP =====
def reset_app():
    global goals, time_left, is_timer_running
    goals = []
    time_left = 0
    is_timer_running = False
    show_home()

# ===== START THE APP =====
show_home()
window.mainloop()