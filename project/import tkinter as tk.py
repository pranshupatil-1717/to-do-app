import tkinter as tk

tasks = []

def add_task():
    task = entry.get()
    if task != "":
        tasks.append(task)
        listbox.insert(tk.END, task)
        entry.delete(0, tk.END)

def delete_task():
    try:
        index = listbox.curselection()[0]
        listbox.delete(index)
        tasks.pop(index)
    except:
        pass

def mark_done():
    try:
        index = listbox.curselection()[0]
        task = listbox.get(index)
        listbox.delete(index)
        listbox.insert(index, task + " ✔")
    except:
        pass

root = tk.Tk()
root.title("To-Do List App")
root.geometry("300x400")

entry = tk.Entry(root, width=25)
entry.pack(pady=10)

add_btn = tk.Button(root, text="Add Task", command=add_task)
add_btn.pack()

listbox = tk.Listbox(root, width=35, height=15)
listbox.pack(pady=10)

delete_btn = tk.Button(root, text="Delete Task", command=delete_task)
delete_btn.pack()

done_btn = tk.Button(root, text="Mark Done", command=mark_done)
done_btn.pack()

root.mainloop()