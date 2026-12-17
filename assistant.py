
import tkinter as tk
from tkinter import messagebox
from datetime import datetime
from plyer import notification

# Daily schedule
schedule = {
    "09:00": "Breakfast",
    "10:00": "Study / Work",
    "12:00": "Drink Water",
    "13:00": "Lunch",
    "15:00": "Take a Break",
    "18:00": "Exercise",
    "20:00": "Dinner",
    "22:00": "Prepare for Sleep"
}

running = False
sent = []

# Main window
root = tk.Tk()
root.title("Daily Planner")
root.geometry("500x650")
root.configure(bg="#151923")


# Show schedule
def refresh():
    for widget in schedule_frame.winfo_children():
        widget.destroy()

    for time in sorted(schedule):
        row = tk.Frame(schedule_frame, bg="#252c3a")
        row.pack(fill="x", pady=4)

        tk.Label(row, text=time, bg="#252c3a",
                 fg="lightblue").pack(side="left", padx=10, pady=10)

        tk.Label(row, text=schedule[time], bg="#252c3a",
                 fg="white").pack(side="left")

        tk.Button(row, text="Delete",
                  command=lambda t=time: delete_task(t)).pack(side="right")


# Add activity
def add_task():
    time = time_entry.get().strip()
    activity = activity_entry.get().strip()

    try:
        datetime.strptime(time, "%H:%M")
    except ValueError:
        messagebox.showerror("Error", "Enter time as HH:MM")
        return

    if not activity:
        messagebox.showerror("Error", "Enter an activity")
    elif time in schedule:
        messagebox.showerror("Error", "Time already exists")
    else:
        schedule[time] = activity
        refresh()


# Delete activity
def delete_task(time):
    del schedule[time]
    refresh()


# Send notification
def send_notification(activity):
    try:
        notification.notify(
            title="Daily Planner",
            message="Time for: " + activity,
            app_name="Daily Planner",
            timeout=10
        )
    except Exception as error:
        print("Notification error:", error)


# Check reminders
def check_reminders():
    if running:
        now = datetime.now()
        time = now.strftime("%H:%M")
        reminder = (now.strftime("%Y-%m-%d"), time)

        if time in schedule and reminder not in sent:
            activity = schedule[time]

            send_notification(activity)
            messagebox.showinfo("Reminder", "Time for: " + activity)

            sent.append(reminder)

        root.after(10000, check_reminders)


# Start reminders
def start():
    global running

    if not running:
        running = True
        status.config(text="RUNNING", fg="green")
        check_reminders()


# Stop reminders
def stop():
    global running
    running = False
    status.config(text="STOPPED", fg="red")


# Interface
tk.Label(root, text="DAILY PLANNER",
         font=("Arial", 24, "bold"),
         bg="#151923", fg="white").pack(pady=20)

status = tk.Label(root, text="STOPPED",
                  bg="#151923", fg="red")
status.pack(pady=10)

tk.Label(root, text="MY DAILY SCHEDULE",
         bg="#151923", fg="white").pack()

schedule_frame = tk.Frame(root, bg="#151923")
schedule_frame.pack(fill="x", padx=20, pady=10)

tk.Label(root, text="ADD NEW ACTIVITY",
         bg="#151923", fg="white").pack(pady=10)

time_entry = tk.Entry(root)
time_entry.pack(pady=5)
time_entry.insert(0, "16:00")

activity_entry = tk.Entry(root)
activity_entry.pack(pady=5)
activity_entry.insert(0, "Read a book")

tk.Button(root, text="ADD ACTIVITY",
          command=add_task).pack(pady=10)

tk.Button(root, text="START",
          command=start, bg="green",
          fg="white").pack(fill="x", padx=25, pady=5)

tk.Button(root, text="STOP",
          command=stop, bg="red",
          fg="white").pack(fill="x", padx=25, pady=5)

# Run application
refresh()
root.mainloop()
