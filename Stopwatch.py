import tkinter as tk
running = False
hours, minutes, seconds,milliseconds = 0, 0, 0, 0
def start():
    global running
    if not running:
        update()
        running = True
def pause():
    global running
    if running:
        stopwatch_label.after_cancel(update_time)
        running = False
def reset():
    global running
    if running:
        stopwatch_label.after_cancel(update_time)
        running = False
    global hours, minutes, seconds, milliseconds
    hours, minutes, seconds,milliseconds = 0, 0, 0, 0
    stopwatch_label.config(text='00:00:00:00')
def update():
    global hours, minutes, seconds, milliseconds
    milliseconds += 10  # Increment by 10 milliseconds

    if milliseconds == 1000:  # 1000 milliseconds = 1 second
        seconds += 1
        milliseconds = 0
    if seconds == 60:
        minutes += 1
        seconds = 0
    if minutes == 60:
        hours += 1
        minutes = 0

    hours_string = f'{hours}' if hours > 9 else f'0{hours}'
    minutes_string = f'{minutes}' if minutes > 9 else f'0{minutes}'
    seconds_string = f'{seconds}' if seconds > 9 else f'0{seconds}'
    milliseconds_string = f'{milliseconds // 10}' if milliseconds > 9 else f'0{milliseconds // 10}'

    stopwatch_label.config(text=hours_string + ':' + minutes_string + ':' + seconds_string + ':' + milliseconds_string)

    global update_time
    update_time = stopwatch_label.after(10, update)  # Update every 10 milliseconds
root = tk.Tk()
root.geometry('500x200')
root.title('Stopwatch')

stopwatch_label = tk.Label(text='00:00:00', font=('Arial', 80))
stopwatch_label.pack()

start_button = tk.Button(text='Start', height=3, width=5, font=('Arial',20), command=start)
start_button.pack(side=tk.LEFT)
pause_button = tk.Button(text='Pause',height=3, width=5, font=('Arial',20),  command=pause)
pause_button.pack(side=tk.LEFT)
reset_button = tk.Button(text='reset',height=3, width=5, font=('Arial',20),  command=reset)
reset_button.pack(side=tk.LEFT)
quit_button = tk.Button(text='Quit',height=3, width=5, font=('Arial',20), command=root.quit)
quit_button.pack(side=tk.LEFT)


root.mainloop()