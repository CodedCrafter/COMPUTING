from flask import Flask, render_template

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
people = []

with open('people.txt') as file:
    for line in file:
        line = line.split(',')
        #splits each line into its data component

        if line[2].startswith('Staff'):
            data = Staff()
            job = 'staff'

        elif line[2].startswith('Student'):
            data = Student()
            job = 'student'

        else:
            data = Person()
            job = 'person'
        #Decides what class it should be

        data.full_name = line[0]
        data.date_of_birth = line[1]
        #enters name and birth into class

        people += [[data.full_name, data.screen_name(), job]]

    print(people)
    
#close file

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('TASK4_3.html',people=people)


if __name__ == '__main__':
    app.run(debug=True, port=5000)
    pass
