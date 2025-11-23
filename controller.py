from flask import Flask, render_template, request, url_for, redirect
import sqlite3
import os
import datetime

# Directory ensuring
current_file_directory = os.path.dirname(os.path.abspath(__file__))
os.chdir(current_file_directory)
print("Current Working Directory:", os.getcwd())

app = Flask(__name__)


def connect_and_query(query):
    '''
    Function that handles the SQL query and the following output into managable datatypes
    
    Output: data - all tuples of the queried table
            col_heads - attribute names of queried table
    '''
    connect = sqlite3.connect('School.db')
    cursor = connect.cursor()
    cursor.execute(query)
    data = cursor.fetchall()
    col_heads = [head[0] for head in cursor.description]
    connect.commit()
    connect.close()
    return data, col_heads

def connect_and_modify(modification):
    connect = sqlite3.connect('School.db')
    cursor = connect.cursor()
    cursor.execute(modification)
    connect.commit()
    connect.close()


@app.route('/')
def start():
    return render_template('base.html')

@app.route('/student_login', methods = ['POST','GET'])
def studentLogin():
    if request.method == 'POST':
        student_ID = request.form['student_ID']
        return redirect(url_for('studentView', stdnt_ID = student_ID))
    else:
        return render_template('studentLoginPAGE.html')

@app.route('/student_login/student_view/<stdnt_ID>', methods = ['POST', 'GET'])
def studentView(stdnt_ID):
    data, col_heads = connect_and_query(f'''SELECT * 
                                        FROM Enroled_in as e
                                        WHERE e.student_id = {stdnt_ID}''')
    if request.method == 'POST':
        # Check if Course exists
        data, colheads = connect_and_query(f'''
                                                SELECT *
                                                FROM Courses 
                                                WHERE course_id = {int(request.form['course_id'])}''')
        if data:
            # Check if Student is enroled (and hence if they should leave the course or join the course)
            data, colheads = connect_and_query(f'''
                                                SELECT *
                                                FROM Enroled_in
                                                WHERE course_id = {int(request.form['course_id'])} AND 
                                                student_id = {int(stdnt_ID)}''')
            if data:
                connect_and_modify(f'''
                                    DELETE FROM Enroled_in
                                    WHERE student_id = {int(stdnt_ID)} AND
                                    course_id = {int(request.form['course_id'])}''')
            else:
                connect_and_modify(f'''INSERT INTO Enroled_in(student_id,course_id,registration_date,completed)
                                    VALUES({int(stdnt_ID)}, {int(request.form['course_id'])},{int(datetime.datetime.today().strftime("%y%m%d"))},'NO')''')
        else:
            return(f'There is no course with ID {int(request.form['course_id'])}.')


    data, col_heads = connect_and_query(f'''SELECT * 
                                        FROM Enroled_in as e
                                        WHERE e.student_id = {stdnt_ID}''')
    data2, col_heads2 = connect_and_query(f'''SELECT * 
                                        FROM Courses as c''')
    

    
    return render_template('studentViewPAGE.html', table = data, colHeads = col_heads, table2 = data2, colHeads2 = col_heads2)

@app.route('/teacher_login', methods = ['GET'])
def teacherLogin():

    return render_template('teacherLoginPAGE.html')


@app.route('/teacher_login/teacher_view', methods = ['POST'])
def teacherView():

    teacher_id = request.form['teacher_ID']
    if not teacher_id:
        # Fixa så du är kvar på samma sida
        return redirect('/teacher_login')
    
    else:
        info, col_heads2= connect_and_query(f'''
                                            SELECT first_name, last_name, email_adress 
                                            FROM Teachers 
                                            WHERE teacher_id = {int(teacher_id)}''')
        
        if info == []:
            info = "Teacher was not found!"
            
            return render_template('teacherViewPAGE.html', nofound=info)

        else:
            first_name = info[0][0]
            last_name = info[0][1]
            email = info[0][2]
        
            data, col_heads = connect_and_query(f'''
                                            SELECT Courses.course_id, credits, study_speed,level
                                            FROM Courses 
                                            INNER JOIN Teachers ON Courses.teacher_id = Teachers.teacher_id 
                                            WHERE Teachers.teacher_id = {int(teacher_id)}''')

            if data == []:
                data = "You have no courses yet!"
                return render_template('teacherViewPAGE.html', nocourse=data, firstname=first_name, lastname = last_name, Email =email)
        
    
        return render_template('teacherViewPAGE.html', table = data, colHeads = col_heads, firstname=first_name, lastname = last_name, Email =email)
    
    


@app.route('/admin-navigation')
def adminView():
    return render_template('adminNavigatePAGE.html')

@app.route('/admin-navigation/administrate-students', methods=['GET', 'POST'])
def adminStudents():
    data, col_heads = connect_and_query(f'''SELECT *
                                        FROM Students''')
    if request.method == 'POST':
        

        try: 
            # Check if Student exists
            data, colheads = connect_and_query(f'''
                                                    SELECT *
                                                    FROM Students 
                                                    WHERE student_id = {int(request.form['remove'])}''')
            if data:
                connect_and_modify(f'''DELETE FROM Students
                                    WHERE student_id = {request.form['remove']}''')
                connect_and_modify(f'''DELETE FROM Enroled_in
                                    WHERE student_id = {request.form['remove']}''')
            else:
                return(f'There is no student with ID {request.form['remove']}')
            
        except:
            list = []
            for head in col_heads:
                list.append(request.form[head])
            # Check 
            data, colheads = connect_and_query(f'''
                                                    SELECT *
                                                    FROM Students 
                                                    WHERE student_id = {int(list[0])}''')
            # Update if there is a student with the same ID
            if data:
                connect_and_modify(f'''UPDATE Students
                                   SET 
                                   student_id = {int(list[0])},
                                   first_name= "{list[1]}", 
                                   last_name= "{list[2]}"
                                   WHERE student_id = {int(list[0])}''')
            # Add a new student if the there is none with that ID    
            else:
                connect_and_modify(f'''INSERT INTO Students(student_id, first_name, last_name)
                            VALUES ( {int(list[0])}, "{list[1]}", "{list[2]}")''')
            
            
        data, col_heads = connect_and_query(f'''SELECT *
                                            FROM Students''')
    
    return render_template('adminViewPAGE.html', table = data, colHeads = col_heads, record_source = 'student')

@app.route('/admin-navigation/administrate-teachers', methods=['GET', 'POST'])
def adminTeachers():
    data, col_heads = connect_and_query(f'''SELECT *
                                        FROM Teachers''')
    if request.method == 'POST':
        try: 
            # Check if Teacher exists
            data, colheads = connect_and_query(f'''
                                                    SELECT *
                                                    FROM Teachers 
                                                    WHERE teacher_id = {int(request.form['remove'])}''')
            if data:
                connect_and_modify(f'''DELETE FROM Teachers
                                    WHERE teacher_id = {request.form['remove']}''')
            else:
                return(f'There is no teacher with ID {request.form['remove']}')
            
        except:
            list = []
            for head in col_heads:
                list.append(request.form[head])
            # Check 
            data, colheads = connect_and_query(f'''
                                                    SELECT *
                                                    FROM Teachers 
                                                    WHERE teacher_id = {int(list[0])}''')
            # Update if there is a teacher with the same ID
            if data:
                connect_and_modify(f'''UPDATE Teachers
                                   SET 
                                   teacher_id = {int(list[0])},
                                   first_name= "{list[1]}", 
                                   last_name= "{list[2]}", 
                                   email_adress = "{list[3]}", 
                                   office_building = "{list[4]}"
                                   WHERE teacher_id = {int(list[0])}''')
            # Add a new teacher if the there is none with that ID    
            else:
                connect_and_modify(f'''INSERT INTO Teachers (teacher_id, first_name, last_name, email_adress, office_building)
                            VALUES ( {int(list[0])}, "{list[1]}", "{list[2]}", "{list[3]}", "{list[4]}")''')
            
        
    data, col_heads = connect_and_query(f'''SELECT *
                                            FROM Teachers''')    

    return render_template('adminViewPAGE.html', table = data, colHeads = col_heads, record_source = 'teacher')

@app.route('/admin-navigation/administrate-courses', methods=['GET', 'POST'])
def adminCourses():
    data, col_heads = connect_and_query(f'''SELECT *
                                        FROM Courses''')
    if request.method == 'POST':
        try: 
            # Check if Course exists
            data, colheads = connect_and_query(f'''
                                                    SELECT *
                                                    FROM Courses 
                                                    WHERE course_id = {int(request.form['remove'])}''')
            if data:
                connect_and_modify(f'''DELETE FROM Courses
                                    WHERE course_id = "{request.form['remove']}"''')
                connect_and_modify(f'''DELETE FROM Enroled_in
                                    WHERE course_id = "{request.form['remove']}"''')
            else:
                return(f'There is no course with ID {request.form['remove']}')
            
        except:
            list = []
            for head in col_heads:
                list.append(request.form[head])
            data, colheads = connect_and_query(f'''
                                                    SELECT *
                                                    FROM Teachers 
                                                    WHERE teacher_id = {int(list[1])}''')
            # Check if the teacher to assign exists
            if data:
                # Check if course exists
                data, colheads = connect_and_query(f'''
                                                        SELECT *
                                                        FROM Courses 
                                                        WHERE course_id = {int(list[0])}''')
                if data:
                    connect_and_modify(f'''UPDATE Courses
                                    SET 
                                    course_id = {int(list[0])},
                                    teacher_id= "{list[1]}", 
                                    credits= "{list[2]}", 
                                    study_speed = "{list[3]}", 
                                    level = "{list[4]}"
                                    WHERE course_id = {int(list[0])}''')
                else:
                    connect_and_modify(f'''INSERT INTO Courses(course_id,teacher_id, credits, study_speed, level)
                                VALUES ( {int(list[0])}, "{list[1]}", "{list[2]}", "{list[3]}", "{list[4]}")''')
            else:
                return(f'There is no teacher with ID {int(list[1])}')
        
    data, col_heads = connect_and_query(f'''SELECT *
                                            FROM Courses''')   

    return render_template('adminViewPAGE.html', table = data, colHeads = col_heads, record_source = 'course')
        

if __name__ == '__main__':
    if not os.path.exists("School.db"):
        from create_db import create_db
        create_db()

    app.run(debug=True,  port=5000)

