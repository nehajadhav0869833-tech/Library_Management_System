from tkinter import *
from tkinter import ttk,messagebox
import sqlite3

# DATABASE
conn = sqlite3.connect("library.db")
cursor = conn.cursor()

cursor.execute("CREATE TABLE IF NOT EXISTS books(id INTEGER PRIMARY KEY,title TEXT,author TEXT)")
cursor.execute("CREATE TABLE IF NOT EXISTS students(id INTEGER PRIMARY KEY,name TEXT)")
cursor.execute("CREATE TABLE IF NOT EXISTS issue(id INTEGER PRIMARY KEY,student TEXT,book TEXT,days INTEGER)")
conn.commit()

# LOGIN
def login():

    if user.get()=="admin" and password.get()=="1234":
        login_window.destroy()
        dashboard()

    else:
        messagebox.showerror("Error","Wrong Login")

# DASHBOARD
def dashboard():

    dash = Tk()
    dash.title("Library Dashboard")
    dash.geometry("500x400")

    Label(dash,text="Library Management System",font=("Arial",18)).pack(pady=20)

    Button(dash,text="Book Management",width=25,command=book_window).pack(pady=5)
    Button(dash,text="Student Management",width=25,command=student_window).pack(pady=5)
    Button(dash,text="Issue Book",width=25,command=issue_book).pack(pady=5)
    Button(dash,text="Search Book",width=25,command=search_book).pack(pady=5)

# BOOK WINDOW
def book_window():

    win = Tk()
    win.title("Books")

    Label(win,text="Book Title").pack()
    title = Entry(win)
    title.pack()

    Label(win,text="Author").pack()
    author = Entry(win)
    author.pack()

    listbox = Listbox(win,width=40)
    listbox.pack()

    def add():

        cursor.execute("INSERT INTO books(title,author) VALUES(?,?)",(title.get(),author.get()))
        conn.commit()

        show()

    def show():

        listbox.delete(0,END)

        cursor.execute("SELECT * FROM books")
        rows = cursor.fetchall()

        for row in rows:
            listbox.insert(END,row[1]+" - "+row[2])

    Button(win,text="Add Book",command=add).pack()
    Button(win,text="Show Books",command=show).pack()

# STUDENT WINDOW
def student_window():

    win = Tk()
    win.title("Students")

    Label(win,text="Student Name").pack()
    name = Entry(win)
    name.pack()

    listbox = Listbox(win,width=40)
    listbox.pack()

    def add():

        cursor.execute("INSERT INTO students(name) VALUES(?)",(name.get(),))
        conn.commit()

        show()

    def show():

        listbox.delete(0,END)

        cursor.execute("SELECT * FROM students")
        rows = cursor.fetchall()

        for row in rows:
            listbox.insert(END,row[1])

    Button(win,text="Add Student",command=add).pack()
    Button(win,text="Show Students",command=show).pack()

# ISSUE BOOK
def issue_book():

    win = Tk()
    win.title("Issue Book")

    Label(win,text="Student Name").pack()
    student = Entry(win)
    student.pack()

    Label(win,text="Book Name").pack()
    book = Entry(win)
    book.pack()

    Label(win,text="Days").pack()
    days = Entry(win)
    days.pack()

    result = Label(win,text="")
    result.pack()

    def issue():

        cursor.execute("INSERT INTO issue(student,book,days) VALUES(?,?,?)",(student.get(),book.get(),days.get()))
        conn.commit()

        messagebox.showinfo("Success","Book Issued")

    def fine():

        d=int(days.get())

        if d>7:
            f=(d-7)*5
            result.config(text="Fine = "+str(f))
        else:
            result.config(text="No Fine")

    Button(win,text="Issue Book",command=issue).pack()
    Button(win,text="Calculate Fine",command=fine).pack()

# SEARCH
def search_book():

    win = Tk()
    win.title("Search Book")

    Label(win,text="Enter Book Name").pack()
    name = Entry(win)
    name.pack()

    result = Label(win,text="")
    result.pack()

    def search():

        cursor.execute("SELECT * FROM books WHERE title=?",(name.get(),))
        row = cursor.fetchone()

        if row:
            result.config(text="Found: "+row[1]+" - "+row[2])
        else:
            result.config(text="Book Not Found")

    Button(win,text="Search",command=search).pack()

# LOGIN WINDOW
login_window = Tk()
login_window.title("Login")
login_window.geometry("300x200")

Label(login_window,text="Username").pack()
user = Entry(login_window)
user.pack()

Label(login_window,text="Password").pack()
password = Entry(login_window,show="*")
password.pack()

Button(login_window,text="Login",command=login).pack(pady=10)

login_window.mainloop()