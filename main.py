from tkinter import *   # type: ignore
from tkinter import ttk

def calculate(algebra: str) -> str:
    result = 0

    return str(result)

def main():
    root = Tk()
    root.minsize(300, 300)
    root.title('Calculator')

    mainframe = ttk.Frame(root, padding=10, relief='groove')
    mainframe.grid(column=0, row=0)
    
    # Input and Output Frame
    inoutframe = ttk.Frame(mainframe, padding=10, relief='groove')
    inoutframe.grid(column=0, row=0, rowspan=2, columnspan=4, sticky=NSEW)

    result = StringVar(value='')
    output = ttk.Label(inoutframe, textvariable=result)
    output.grid(column=0, row=0, sticky=EW)
    

    algebra = StringVar(value='')
    input = ttk.Label(inoutframe, textvariable=algebra)
    input.grid(column=0, row=1, sticky=EW)

    # Button Frame
    buttons = ttk.Frame(mainframe, padding=5, borderwidth=5, relief='groove')
    buttons.grid(column=0, row=2, columnspan=4, rowspan=6)
    ttk.Button(buttons, text='AC', command= lambda: algebra.set('')).grid(column=0, row=2, columnspan=2, sticky=EW)
    ttk.Button(buttons, text='C', command= lambda: algebra.set(algebra.get()[:-1])).grid(column=2, row=2, columnspan=2, sticky=EW)
    
    ttk.Button(buttons, text='(', command= lambda: algebra.set(algebra.get() + '(')).grid(column=0, row=3)
    ttk.Button(buttons, text=')', command= lambda: algebra.set(algebra.get() + ')')).grid(column=1, row=3)
    ttk.Button(buttons, text='/', command= lambda: algebra.set(algebra.get() + '/')).grid(column=2, row=3)
    ttk.Button(buttons, text='*', command= lambda: algebra.set(algebra.get() + '*')).grid(column=3, row=3)
    
    ttk.Button(buttons, text='7', command= lambda: algebra.set(algebra.get() + '7')).grid(column=0, row=4)
    ttk.Button(buttons, text='8', command= lambda: algebra.set(algebra.get() + '8')).grid(column=1, row=4)
    ttk.Button(buttons, text='9', command= lambda: algebra.set(algebra.get() + '9')).grid(column=2, row=4)
    ttk.Button(buttons, text='-', command= lambda: algebra.set(algebra.get() + '-')).grid(column=3, row=4)

    ttk.Button(buttons, text='4', command= lambda: algebra.set(algebra.get() + '4')).grid(column=0, row=5)
    ttk.Button(buttons, text='5', command= lambda: algebra.set(algebra.get() + '5')).grid(column=1, row=5)
    ttk.Button(buttons, text='6', command= lambda: algebra.set(algebra.get() + '6')).grid(column=2, row=5)
    ttk.Button(buttons, text='+', command= lambda: algebra.set(algebra.get() + '+')).grid(column=3, row=5)

    ttk.Button(buttons, text='1', command= lambda: algebra.set(algebra.get() + '1')).grid(column=0, row=6)
    ttk.Button(buttons, text='2', command= lambda: algebra.set(algebra.get() + '2')).grid(column=1, row=6)
    ttk.Button(buttons, text='3', command= lambda: algebra.set(algebra.get() + '3')).grid(column=2, row=6)
    

    def enter_pressed():
        result.set(calculate(algebra.get()))
        algebra.set('')

    ttk.Button(buttons, text='=', command=enter_pressed).grid(column=3, row=6, rowspan=2, sticky=NS)
    root.bind('<Return>', enter_pressed())

    ttk.Button(buttons, text='.', command= lambda: algebra.set(algebra.get() + '.')).grid(column=0, row=7)
    ttk.Button(buttons, text='0', command= lambda: algebra.set(algebra.get() + '0')).grid(column=1, row=7)
    
    # for child in buttons.winfo_children():

    
    root.mainloop()

if __name__ == '__main__':
    main()