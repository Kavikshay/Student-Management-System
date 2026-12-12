import os
import shutil
from pathlib import Path
import csv
import json
from datetime import datetime
class student:
    def __init__(self,roll_no,name,age,course,marks,grade):
        self.roll_no=roll_no
        self.name=name
        self.age=age
        self.course=course
        self.marks=marks
        self.grade=grade
        self.add_data(self)
    @staticmethod
    def add_data(self):
        try:
            now=datetime.now().strftime('%Y-%m-%d')
            path=Path('student_data.csv')
            if path.exists() == False:
                path.touch(exist_ok=True)
            else:
                print('file created')
                with open('student_data.csv','a+',newline='',encoding='utf-8')as file:
                    write=csv.DictWriter(file,fieldnames=['roll_no','name','age','course','marks','grade','date'])
                    data={'roll_no':self.roll_no,'name':self.name,'age':self.age,'course':self.course,'marks':self.marks,'grade':self.grade,'date':now}
                    if os.path.getsize('student_data.csv')==0:
                        write.writeheader()
                        write.writerow(data)
                        print("\n data is added \n")
                    else:
                        file.seek(0)
                        read=csv.DictReader(file)
                        id=False
                        for row in read:
                            if self.roll_no==int(row['roll_no']):
                                id=True
                        if id==False:
                            write.writerow(data)
                            print("\n data is added \n")
                        else:
                            print('roll_no already in the data enter another roll no')
        except (OSError, ValueError, csv.Error) as e:
            print('Error adding student data:', e)

            
    @staticmethod
    def view_data():
        try:
            found=True
            path=Path('student_data.csv')
            if not path.exists():
                print('file not found first add data then you can see the data')
                found=False
            if os.path.getsize('student_data.csv')==0:
                print('file is empty')
                found=False
            if found==True:    
                with open('student_data.csv','r',newline='',encoding='utf-8')as file:
                    read=csv.DictReader(file)
                    return list(read)
        except (OSError, csv.Error) as e:
            print('Error reading student data:', e)
            return []
    @classmethod
    def search(cls,key,value):
        try:
            data=cls.view_data()
            count=False
            for row in data:
                if row.get(key,"").strip().lower()==value.strip().lower():
                    print('roll no:',row['roll_no'])
                    print('name:',row['name'])
                    print('age:',row['age'])
                    print('course:',row['course'])
                    print('marks:',row['marks'])
                    print('grade:',row['grade'])
                    print('date:',row['date'])
                    print()
                    count=True
                if count==False:
                    print(f'no data fount with{key} and {value}')
        except Exception as e:
            print('Error searching student:', e)

class edit_student:
    @classmethod
    def update(cls):
        try:
            roll=int(input('enter roll no:'))
            data=student.view_data()
            std=[]
            found=False
            for i in data:
                if int(i['roll_no'])==roll:
                    print('1. to update name')
                    print('2. to update age')
                    print('3. to update course')
                    print('4. to update marks')
                    choice=int(input('enter your choice:'))
                    if choice==1:
                        name=input('enter student new name:')
                        i['name']=name
                    elif choice==2:
                        age=input('enter student new age:')
                        i['age']=age
                    elif choice==3:
                        course=input('enter student new course:')
                        i['course']=course
                    elif choice==4:
                        marks=int(input('enter student new marks:'))
                        if marks>=0 and marks<=100:
                            i['marks']=marks
                            if marks>=90:
                                grade='A'
                            elif marks>=80:
                                grade='B'
                            elif marks>=70:
                                grade='C'
                            elif marks>=60:
                                grade='D'
                            else:
                                grade="F"
                            i['grade']=grade
                        else:
                            break
                    found=True
                std.append(i)
            if found:
                with open('student_data.csv','w',newline="",encoding='utf-8')as file:
                    write=csv.DictWriter(file,fieldnames=['roll_no','name','age','course','marks','grade','date'])
                    write.writeheader()
                    write.writerows(std)
                    print('\n data is updated \n')
            else:
                print('roll_no not found try again')
        except ValueError:
            print('Invalid input! Please enter numbers where required.')
        except (OSError, csv.Error) as e:
            print('Error updating student:', e)

    @staticmethod
    def deleat():
        try:
            roll=int(input('enter roll_no to delete data:'))
            data=student.view_data()
            std=[]
            found=False
            for i in data:
                if int(i['roll_no'])==roll:
                    found=True
                else:
                    std.append(i)
            if found:
                with open('student_data.csv','w',newline="",encoding='utf-8')as file:
                    write=csv.DictWriter(file,fieldnames=['roll_no','name','age','course','marks','grade','date'])
                    write.writeheader()
                    write.writerows(std)
                    print('\n data is deleted \n')
        except ValueError:
            print('Invalid roll number! Please enter a valid integer.')
        except (OSError, csv.Error) as e:
            print('Error deleting student:', e)
class details:
    @staticmethod
    def report():
        try:
            data=student.view_data()
            print('total students:',len(data))
            high=0
            topper=None
            low=float('inf')
            fail=None
            total=0
            total_fale=0
            total_pass=0
            top=[]
            for i in data:
                total+=int(i['marks'])
                if int(i['marks'])>high:
                    high=int(i['marks'])
                    topper=i['name']
                if int(i['marks'])<low:
                    low=int(i['marks'])
                    fail=i['name']
                if i['grade']=='F':
                    total_fale+=1
                else:
                    total_pass+=1
                top.append({'name':i['name'],'marks':i['marks'],'course':i['course']})
            print('topper:',topper,'marks:',high)
            print('failed student:',fail,'marks:',low)
            print('\n average marks:',total/len(data))
            print('\n total passed students:',total_pass)
            print('total failed students:',total_fale)
            print('\n =========== TOP3 STUDENTS ===========\n')
            sorted_students = sorted(top,key=lambda x: (x["marks"], x["name"],x['course']),reverse=True)
            for j in sorted_students[:3]:
                print('name:',j['name'])
                print('marks:',j['marks'])
                print('course:',j['course'])
                print()
        except (ValueError, ZeroDivisionError) as e:
            print('Error calculating report:', e)
class convert:
    @staticmethod
    def convert_json():
        try:
            data=student.view_data()
            file_json=input('enter json file name to save data:')
            path=Path(file_json)
            if path.exists():
                with path.open('w',encoding='utf-8')as file:
                    json.dump(data,file,indent=4)
            else:
                print('file dont exists ')
        except (OSError, TypeError) as e:
            print('Error exporting to JSON:', e)
while True:
    print('===== STUDENT MANAGEMENT SYSTEM =====')
    print('')
    print('1. Add Student')
    print('2. View All Students')
    print('3. Search Student')
    print('4. Update Student')
    print('5. Delete Student')
    print('6. Calculate Class Statistics')
    print('7. Export Student Data to JSON')
    print('8. Exit')
    choice=int(input('enter your choice:'))
    if choice==8:
        break
    elif choice==1:
        roll_no=int(input('enter student roll no:'))
        if roll_no>=1:
            name=input('enter student name:')
            age=int(input('enter student age:'))
            if age>=1:
                course=input('enter student course:')
                marks=int(input('enter student marks:'))
                if marks>=0 and marks<=100:
                    if marks>=90:
                        grade='A'
                    elif marks>=80:
                        grade='B'
                    elif marks>=70:
                        grade='C'
                    elif marks>=60:
                        grade='D'
                    else:
                        grade="F"
                    try:
                        student(roll_no,name,age,course,marks,grade)
                    except ValueError as e:
                        print('error:',e)
                else:
                    print('wrong marks enter again')
            else:
                print('wrong age enter again')
        else:
            print('wrong roll no')
    elif choice==2:
        data=student.view_data()
        for row in data:
            print('roll no:',row['roll_no'])
            print('name:',row['name'])
            print('age:',row['age'])
            print('course:',row['course'])
            print('marks:',row['marks'])
            print('grade:',row['grade'])
            print('date:',row['date'])
            print()
    elif choice==3:
        print('1. search by name ')
        print('2. search by roll_no')
        print('3. search by course')
        a=int(input(':'))
        if a==1:
            name=input('enter name:')
            print()
            student.search('name',name)
        elif a==2:
            roll=input('enter roll no:')
            print()
            student.search('roll_no',roll)
        elif a==3:
            course=input('enter course name:')
            print()
            student.search('course',course)
        else:
            print('wrong choice')
    elif choice==4:
        edit_student.update()
    elif choice==5:
        edit_student.deleat()
    elif choice==6:
        details.report()
    elif choice==7:
        convert.convert_json()
