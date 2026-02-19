
class School:
    schools_list=[]
    def __init__(self,name):
        self.name=name
        self.teachers=[]
        School.schools_list.append(self)
    
    def show_schools(cls):
        for s in cls.schools_list:
            print(s)
                
        
    def find_teacher(self,teacher:str):
        for t in self.teachers:
            x=t.name
            if x==teacher:
               print(f'find teacher! {teacher} works in {self.name}')
               return True
        print(f'{teacher} does not work in {self.name}')
        return False
               
    def teacher_count(self):
        print(len(self.teachers))

                
s1=School('farabi')
s2=School ('vahdat')

for s in School.schools_list:
    print(s.name)         
            
class Teacher:
    teachers_list=[]
    def __init__(self,name,school:School):
        self.name=name
        self.school=school
        school.teachers.append(self)
        Teacher.teachers_list.append(self)
        
    def transfer(self,new_school:School):
        self.school.teachers.remove(self)
        self.school=new_school
        self.school.teachers.append(self)
        print(f'teacher transfer to {self.school.name}')
        


t1=Teacher('amir',s1)
t2=Teacher('mahdi',s2)
t3=Teacher('soroush',s2)
t4=Teacher('ahmad',s1)
t5=Teacher('hasan',s2)
for t in s1.teachers:
    print(t.name)

s1.find_teacher('mahdi') 
s2.teacher_count()

for t in Teacher.teachers_list:
    print(t.name)    