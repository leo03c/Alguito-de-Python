import os
import tkinter as tkin

app = tkin.Tk()

app.title("Buscador de Enlaces")
app.geometry("600x400")


lb1 = tkin.Label(app, text="Incerte la ruta que desea analizar")
lb1.place(x=200, y=50)

e1 = tkin.Entry(app, width=60)
e1.place(x=110, y=80)


app.mainloop()


"""print("Ingrese la ruta, el nombre del archivo y el tipo de archivo")
root = input()
root = root.replace("\\", "/")
h = open(root)
# print(h.read())
nhay = False
for i in h.readlines():
    if i.startswith("https:"):
        print(i)
        nhay = True

if nhay:
    print("No hay enlaces en este Documento")
h.close()"""
