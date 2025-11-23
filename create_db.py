import sqlite3
import os
from random import random , choice
from name_to_List import finalLastNames, finalFirstNames, office
import random

# Directory ensuring
current_file_directory = os.path.dirname(os.path.abspath(__file__))
os.chdir(current_file_directory)
print("Current Working Directory:", os.getcwd())

try:
    os.remove("School.db")
except:
    pass


definition = """

CREATE TABLE Courses(
    course_id integer,
    teacher_id integer,
    credits real,
    study_speed real,
    level text,
    PRIMARY KEY (course_id)
    
);

CREATE TABLE Teachers(
    teacher_id integer,
    first_name text,
    last_name text,
    email_adress text,
    office_building text,
    PRIMARY KEY (teacher_id),
    FOREIGN KEY (teacher_id) REFERENCES Courses(teacher_id) ON DELETE CASCADE
);


CREATE TABLE Students(
    student_id integer,
    first_name text,
    last_name text,
    PRIMARY KEY (student_id)
);

CREATE TABLE Enroled_in(
    student_id integer,
    course_id integer,
    registration_date integer,
    completed bool, 
    PRIMARY KEY (student_id, course_id, registration_date),
    FOREIGN KEY (student_id) REFERENCES Students(student_id) ON DELETE CASCADE,
    FOREIGN KEY (course_id) REFERENCES Courses(course_id) ON DELETE CASCADE
    
);


"""



connection = sqlite3.connect("School.db")

def define_db():
    cursor = connection.cursor()
    for command in definition.split(";"):
        cursor.execute(command)
    return cursor


cursor=define_db()


def add_student(i):
    cursor.execute(f"""INSERT INTO Students (student_id, first_name, last_name) VALUES (
                   {i+1}, "{finalFirstNames[i]}", "{finalLastNames[i]}")""")
    connection.commit()

def add_teacher(i):
    cursor.execute(f"""INSERT INTO Teachers (teacher_id, first_name, last_name, email_adress, office_building) VALUES (
                   {i+100}, "{finalFirstNames[i]}", "{finalLastNames[i]}", 
                   "{finalFirstNames[i] + finalLastNames[i] + str("@school.com")}", "{office[i]}"
                   
                   )""")
    connection.commit()

def add_courses(i):
    cursor.execute(f"""INSERT INTO Courses (course_id, teacher_id, credits, study_speed, level) VALUES (
                   {i+1000}, {random.randint(1, 20)+100}, {random.choice(["7.5", "15", "3", "10", "30"])}, "{random.choice(["100%", "75%", "50%", "25%", "30%"])}", "{random.choice(["Advanced", "Beginner", "Master", "Doctor"])}"
                   )""")
    connection.commit()

def enroled_in():
    cursor.execute(f"""INSERT INTO Enroled_in (student_id, course_id, registration_date, completed) VALUES (    
                   "1", "1047", "250215", "NO" ),
                    ("1", "1048", "250105", "NO" ), 
                    ("1", "1049", "240525", "NO" )
                     """)
    
    cursor.execute(f"""INSERT INTO Enroled_in (student_id, course_id, registration_date, completed) VALUES (
                   "60", "1031", "250101", "YES" )""")

    connection.commit()

number=len(finalFirstNames)
for i in range (0, number):
    add_student(i)
for i in range (0, 20):
    add_teacher(i)
for i in range (0, 60):
    add_courses(i)

enroled_in()

