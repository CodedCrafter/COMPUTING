#TASK4 2
import sqlite3

class Person:
    def __init__(self):
        self.full_name = ''
        self.date_of_birth = ''

    def is_adult(self):
        birth = int(self.date_of_birth.split('-')[0])
        #obtains birth year as an interger
        
        if 2026 - birth > 18:
            return 1
        
        else:
            return 0

    def screen_name(self):
        name = self.full_name.strip()
        #removes spaces from name
        date = self.date_of_birth.split('-')
        #splits date of birth into a list of [YYYY, MM, DD]

        return name + date[1] + date[2]

class Staff(Person):
    def screen_name(self):
        return super().screen_name() + 'Staff'
        #adds 'Staff' to the end of screen name

    def is_adult(self):
        return 1
        #always returns true

class Student(Person):
    def is_adult(self):
        return 0
        #always returns false


#main
with open('people.txt') as file:
    conn = sqlite3.connect('school.db')
    cursor = conn.cursor()
    
    cursor.execute("DROP TABLE IF EXISTS People;")
    #drops table People before creating new table 
    
    with open('TASK4_1.sql') as sql:
        command = sql.read()
    #close file
        
    cursor.execute(command)
    #executes TASK4_1.sql

    for line in file:
        line = line.split(',')
        #splits each line into its data component

        if line[2].startswith('Staff'):
            data = Staff()

        elif line[2].startswith('Student'):
            data = Student()

        else:
            data = Person()
        #Decides what class it should be

        data.full_name = line[0]
        data.date_of_birth = line[1]
        #enters name and birth into class

        cursor.execute("""
            INSERT INTO People (Full_Name, Date_Of_Birth, ScreenName, IsAdult)
            VALUES (?, ?, ?, ?);
        """, (data.full_name, data.date_of_birth, data.screen_name(), data.is_adult()))
        #inserts data into People.db
        
    conn.commit()
    conn.close()     
#close file
