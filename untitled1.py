from tkinter import *
import mysql.connector
from PIL import Image, ImageTk

mydb = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "",
    database = "chhapro")

if mysql.connector.connect:
    print("Successfully connected")
cursor = mydb.cursor()
def get_info():
    t1 = b1.get()
    cursor.execute(f"SELECT * FROM students_info where Student_key = {t1}")
    s = cursor.fetchone()
    cursor.execute(f"SELECT * FROM student_images where Student_key = {t1}")
    s2 = cursor.fetchone()

    win2 = Toplevel(win)

    win2.geometry("1000x750")
    b0 = Label(win2, text = f"Student Key: {s[0]}")
    b0.place(x=425,y=400)
    b2 = Label(win2, text = f"Name: {s[1]}")
    b2.place(x=425,y=425)
    b3 = Label(win2, text = f"Semester: {s[2]}")
    b3.place(x=425,y=450)
    b4 = Label(win2, text = f"Course: {s[3]}")
    b4.place(x=425,y=475)
    pathh = str(s2[2])
    img = Image.open(f"{pathh}")
    img = img.resize((150, 150))
    photo = ImageTk.PhotoImage(img)
    image_label = Label(win2, image=photo)
    image_label.image = photo
    image_label.place(x=425, y=150)


    
win = Tk()
win.geometry("1000x750")
b0 = Label(win, text = "USERNAME: ")
b0.place(x=425,y=375)
b1 = Entry(win)
b1.place(x = 500,y=375)
b2 = Button(win, text = "Click me to get info", command = get_info).place (x = 500, y= 400)
