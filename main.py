from cgitb import text
from msilib.schema import ComboBox
from sre_parse import State
from tkinter import *
import pyttsx3
import tkinter.messagebox as tsmg
from tkinter.filedialog import askopenfilename,asksaveasfilename
from tkinter import font,colorchooser,ttk
from tkinter.scrolledtext import *
from tkinter.font import Font, families


engine=pyttsx3.init()

def newFile():

    global file
    file=None
    textArea.delete(1.0,END)


def openFile():
    global file
    file=None
    file=askopenfilename(defaultextension=".txt",filetypes=[("All Files","*.*"),
                                                            ("Text Documents","*.txt")])
    if file=="":
        file=None
    else:
        textArea.delete(1.0,END)
        f=open(file,"r")
        textArea.insert(1.0,f.read())
        f.close()

def saveFile():
    global file
    if file==None:   #Saving file for first time
        file=asksaveasfilename(initialfile="Untitled.txt",defaultextension=".txt",
                            filetypes=[("All Files","*.*"),
                                        ("Text Document","*.txt")])
        if file=="":    # If No file selected
            file=None
        else:           # If file name is given
            f=open(file,'w')
            f.write(textArea.get(1.0,END))
            f.close()
    
    else:
        f=open(file,'w')
        f.write(textArea.get(1.0,END))
        f.close()


def tts():
    engine.say(textArea.get(1.0,END))
    engine.runAndWait()

def exitApp():
    window.destroy()

def cutOper():
    textArea.event_generate("<<Cut>>")

def copyOper():
    textArea.event_generate("<<Copy>>")

def pasteOper():
    textArea.event_generate("<<Paste>>")

def select_all(event=None):
    textArea.tag_add('sel', '1.0', 'end')
    return "break"

def about():
    tsmg.showinfo("About","GUI TextEditor is a program that allows user to create,edit and save text files.\n\nText-to-Speech reads the text written in text area,\n\nNotePad developed by Group 2 [Rahul S Renjith,Abhinav S Kumar,G.S Devadath,Benoy Baby]")

window =Tk()
window.geometry("644x788")
window.minsize(420,420)
window.title("GUI Text Editor")

#Adding Tool Bar
tool_bar_label=ttk.Label(window)
tool_bar_label.pack(side=TOP,fill=X)
#Font Family
font_tuple=font.families()
font_family=StringVar()
font_box=ttk.Combobox(tool_bar_label,width=30,textvariable=font_family,state="readonly")
font_box["values"]=font_tuple
font_box.current(font_tuple.index("Arial"))
font_box.grid(row=0,column=0,padx=5,pady=5)

#Font size box
size_variable = IntVar()
font_size=ttk.Combobox(tool_bar_label,width=20,textvariable=size_variable,state="readonly")
font_size["values"]=tuple(range(8,100,2))
font_size.current(4)
font_size.grid(row=0,column=1,padx=5)

#bold button
boldicon=PhotoImage(file="Icons/Bold.png")
bold_btn=ttk.Button(tool_bar_label,image=boldicon)
bold_btn.grid(row=0,column=2,padx=5)

#italics button
italics_icon=PhotoImage(file="Icons/italic.png")
italics_btn=ttk.Button(tool_bar_label,image=italics_icon)
italics_btn.grid(row=0,column=3,padx=5)


#font_color button
font_color_icon=PhotoImage(file="Icons/color-wheel.png")
font_color_btn=ttk.Button(tool_bar_label,image=font_color_icon)
font_color_btn.grid(row=0,column=5,padx=5)

#font family functions
font_now = "Arial"
font_size_now=16

def change_font(window):
    global font_now
    font_now=font_family.get()
   
    textArea.tag_add('font_style','sel.first','sel.last')
    textArea.tag_configure('font_style',font=(font_now,font_size_now))

def change_size(window):
    global font_size_now
    font_size_now=size_variable.get()    
    textArea.tag_add('font_size','sel.first','sel.last')
    textArea.tag_configure('font_size',font=(font_now,font_size_now))



font_box.bind("<<ComboboxSelected>>",change_font)
font_size.bind("<<ComboboxSelected>>",change_size)
#bold function

def bold_fun():
    try:
        current_tags =textArea.tag_names("sel.first")
        if "bold" in current_tags:
            textArea.tag_remove("bold", "sel.first", "sel.last")
        else:
            textArea.tag_add("bold", "sel.first", "sel.last")
            
            textArea.tag_configure("bold", font=(font_now,font_size_now,"bold"))
    except:
        pass

    
bold_btn.configure(command=bold_fun)
#Italic function
def italic_fun():
    try:
        current_tags = textArea.tag_names("sel.first")
        if "italic" in current_tags:
            textArea.tag_remove("italic", "sel.first", "sel.last")
            
        else:
            textArea.tag_add("italic", "sel.first", "sel.last")
            textArea.tag_configure("italic", font=(font_now,font_size_now,"italic"))
    except:
        pass
italics_btn.configure(command=italic_fun)

#Color chooser
def Color_choose():
   
    (triple, hexstr) = colorchooser.askcolor()
    textArea.tag_add('color','sel.first','sel.last')
    textArea.tag_configure('color',foreground=hexstr)
   
    
font_color_btn.configure(command=Color_choose)

# Add Text Area
textArea=Text(window)
textArea.config(wrap="word",relief=FLAT)
textArea.pack(expand=True,fill=BOTH)
textArea.focus_set() #To make cursor active without clicking


file =None
# Adding Menu Bar
MenuBar=Menu(window)
# Adding File Menu
fileMenu=Menu(MenuBar,tearoff=0)
fileMenu.add_command(label='New',command=newFile)
fileMenu.add_command(label='Open',command=openFile)
fileMenu.add_command(label='Save',command=saveFile)
fileMenu.add_separator()
fileMenu.add_command(label='Text-To-Speech',command=tts)
fileMenu.add_separator()
fileMenu.add_command(label='Exit',command=exitApp)
MenuBar.add_cascade(label='File',menu=fileMenu)
# File Menu Ends

# Adding Edit Menu
editMenu=Menu(window,tearoff=0)
editMenu.add_command(label='Cut',command=cutOper)
editMenu.add_command(label='Copy',command=copyOper)
editMenu.add_command(label='Paste',command=pasteOper)
editMenu.add_separator()
editMenu.add_command(label='Select All', command=select_all)
MenuBar.add_cascade(label='Edit',menu=editMenu)
# Edit Menu Ends

# Adding Help Menu
helpMenu=Menu(window,tearoff=0)
helpMenu.add_command(label='About Notepad',command=about)
MenuBar.add_cascade(label='Help',menu=helpMenu)
# Help Menu Ends

# Adding Scroll Bar

scroll=Scrollbar(textArea)
scroll.pack(side=RIGHT,fill=Y)
scroll.config(command=textArea.yview)
textArea.config(yscrollcommand=scroll.set)

window.config(menu=MenuBar)
window.mainloop()