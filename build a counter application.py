print("//title: Build a counter application")
print("//Admission:23scse1040542")
print("//Name:Harsh Gupta")
print()


import tkinter as tk

def increase_count():
    global count
    count += 1
    label.config(text=f"Count: {count}")

count = 0

root = tk.Tk()
root.title("Counter App")

label = tk.Label(root, text="Count: 0", font=("Arial", 18))
label.pack(padx=20, pady=10)

button = tk.Button(root, text="Click to Increment", command=increase_count)
button.pack(pady=10)

root.mainloop()


