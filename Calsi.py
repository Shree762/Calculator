from tkinter import*

#create main window

root = Tk()
root.title("Simple calculator")
root.geometry("350x500")
root.resizable(False , False)

#Entry Widget
expression = ""

entry = Entry(root,font = ("Arial",20),bd=10,relief=RIDGE,justify="right")
entry.pack(fill="both", ipadx=8, ipady=15, padx=10, pady=10)

#Function
def press (key):
    global expression
    expression+=str(key)
    entry.delete(0, END)
    entry.insert(END, expression)

def clear():
    global expression
    expression = ""
    entry.delete(0, END)

def calculator():
    global expression
    try:
        result=str(eval(expression))
        entry.delete(0, END)
        entry.insert(END, result)
        expression=result
    except:
        entry.delete(0, END)
        entry.insert(END,"Error")
        expression=""

#Button frame
frame=Frame (root)
frame.pack()
buttons=[
    ['7','8','9','/'],
    ['4','5','6','*'],
    ['1','2','3','-'],
    ['0','.','=','+']         
]

for row in buttons:
    row_frame = Frame(frame) 
    row_frame.pack(expand=True, fill="both")
    for button in row:
       if button == "=":
           cmd= calculator
       else:
           cmd = lambda x=button: press(x)      
       Button (
           row_frame,
           text = button,
           font = ("Arial",18),
           width=5,
           height=2,
           command=cmd
       ).pack(side=LEFT,expand=True,fill="both")

#clear Button
Button(
    root,
    text="clear",
    font=("Arial",18),
    command=clear,
    height=2
 ).pack(fill="both", padx=10, pady=10)

root.mainloop()    