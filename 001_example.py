from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from tkinter.filedialog import askopenfilename
from tkinter.filedialog import asksaveasfilename
from pypdf import PdfWriter

def addFile():
	filename = askopenfilename(filetypes=[("PDF files", ".pdf")])
	lbox.insert(END,filename)

def removeFile(*args):
	for item in lbox.curselection():
		lbox.delete(item)

def mergePdfs(*args):

	merger = PdfWriter()
	pdfs = lbox.get(0,END)
	filename = asksaveasfilename(filetypes=[("PDF files", ".pdf")])
	output_filename = filename+".pdf"
	for pdf in pdfs:
	    merger.append(pdf)
	merger.write(output_filename)
	merger.close()
	messagebox.showinfo('Merge PDFs', 'Process completed!')
	lbox.delete(0,END)

root = Tk()
# root.iconbitmap('Icon HLJ.ico')
root.title("Merge PDFs")

mainframe = ttk.Frame(root, padding="3 3 12 12")
mainframe.grid(column=0, row=0, sticky=(N, W, E, S))
root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)

ttk.Button(mainframe, text="Add file", command=addFile).grid(column=1, row=1, sticky=(W,E))
ttk.Button(mainframe, text="Remove file", command=removeFile).grid(column=2, row=1, sticky=(W,E))

lbox = Listbox(mainframe, height=5, width=80)
lbox.grid(column=1, row=3, columnspan=3, sticky=E)

ttk.Button(mainframe, text="Merge PDFs", command=mergePdfs).grid(column=2, row=4, sticky=(W,E))
ttk.Button(mainframe, text="Exit", command=root.destroy).grid(column=3, row=4, sticky=E)

for child in mainframe.winfo_children(): 
    child.grid_configure(padx=5, pady=5)

root.mainloop()



