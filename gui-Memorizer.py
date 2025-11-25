from tkinter import *
from tkinter.filedialog import*

window = Tk()
window.title("Memorizer")

def OpenFile():
    fin=askopenfile(title="Open File")
    #if filename is selected
    if fin is not None:
        #delete items from listbox
        listbox.delete(0,END)
        items=fin.readlines()
        for item in items:
            listbox.insert(END,item.strip())

def saveFile():
    fout = asksaveasfile(defaultextension=".txt")      
    if fout is not None:
        for item in listbox.get(0,END):
            print(item.strip(),file=fout)

        listbox.delete(0,END)

def addItem():
    listbox.insert(END,item.get())
    item.delete(0,END)

def deleteItem():
    selected = listbox.curselection()
    if selected:
        listbox.delete(selected[0])

fOpen = Button(window,text="open",width=15, command=OpenFile)
lDelete = Button(window,text="delete",width=15, command=deleteItem)
fSave = Button(window,text="Save", width=15, command=saveFile)

fOpen.pack(side=LEFT,padx=5,pady=5)
lDelete.pack(side=RIGHT,padx=5,pady=5)
fSave.pack(padx=5,pady=5) 

lAdd = Button(window,text="ADD",width=15,command=addItem)
item = Entry(window,width=35)

lAdd.pack(padx=5,pady=5)
item.pack(padx=5,pady=5)

frame=Frame(window)
scrollbar = Scrollbar(frame,orient="vertical")
scrollbar.pack(side=RIGHT,fill=Y)

listbox = Listbox(frame,width=70,yscrollcommand=scrollbar.set,bg="red")
for i in range(1,100):
    listbox.insert(END,"List"+str(i))


listbox.pack(side=LEFT,padx=5)
scrollbar.config(command=listbox.yview)

frame.pack(side=RIGHT)

mainloop()