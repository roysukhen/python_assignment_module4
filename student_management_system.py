
class Student:
    def __init__(self, name, student_id, email, age, department):
        self.name=name
        self.student_id=student_id
        self.__email=email # Private
        self.age=age
        self.department=department
        
    def display_info(self):
        print(f"Student Type : {self.get_student_type()}")      
        print(f"Student Name : {self.name}")
        print(f"Student ID   : {self.student_id}")
        print(f"Email Address: {self.__email}") # Private Attribute
        print(f"Age          : {self.age}")
        print(f"Department   : {self.department}")
        
        if hasattr(self, "semester"):
            print(f"Semester: {self.semester}")
        if hasattr(self, "research_topic"):
            print(f"Research Topic: {self.research_topic}")    
            
    
    # Method Overloading using *args
    def calculate_result(self, *marks):
        if len(marks)==0:
            print("No marks provided")
            return
        
        mark=sum(marks)  
        average=mark/len(marks)     
        if  average>=80:
            grade="A+"
        elif average>=70 and average<=79:
            grade="A"
        elif average>=60 and average<=69:
            grade="A-" 
        elif average>=50 and average<=59:
            grade="B" 
        elif average>=40 and average<=49:
            grade="C"
        elif average>=33 and average<=39:
            grade="D"  
        else:
            grade="F"   
             
        print(f"Total Marks : {mark}")
        print(f"Average Marks : {average:.2f}") 
        print(f"Grade : {grade}")   
                        
               
    
    def get_student_type(self): 
        return "General Student"          
   
    # Getter method for private email
    def get_email(self):
        return self.__email
    
    # Setter method for private email
    def set_email(self, new_email):
        if "@" in new_email:
            self.__email=new_email
        else:
            print("Invalid email")    
            
    
class UndergraduateStudent(Student): # Class inheritence
    def __init__(self, name, student_id, email, age, department,semester):
        
        super().__init__(name, student_id, email, age, department)
        self.semester=semester
    
    # Method Overriding    
    def get_student_type(self):
        return "Undergraduate Student"    

class GraduateStudent(Student): # Class inheritence
    def __init__(self, name, student_id, email, age, department, research_topic):
        super().__init__(name, student_id, email, age, department)
        self.research_topic=research_topic
        
    # Method Overriding
    def get_student_type(self):
        return "Graduate Student"    
                
stu1=Student("Mina", "002", "mina@gmail.com", 21, "Mechanical Engineering")
stu2=UndergraduateStudent("Karim", "008", "karim@gmail.com", 22, "Civil Engineering", "5th Semester")
stu3=GraduateStudent("Badal", "010", "badal@gmail.com", 24, "Electrical Engineering", "Power Electronics")
     
#Display students information with calculate results
stu1.display_info()
print("\n****Result*****")
stu1.calculate_result(70,80,60)  

print("---------------------------------")       

stu2.display_info() 
print("\n****Result*****")
stu2.calculate_result(80,85,90,70)  

print("---------------------------------")

stu3.display_info()
print("\n****Result*****")
stu3.calculate_result(75,85,78,95,86) 

# Polymorphism
students=[stu1, stu2, stu3]
print("------------------------")
print("Student Type Information")
print("------------------------")
# Same method, different output depending on object type
for student in students:
    print(f"{student.name} : {student.get_student_type()}")

# Encapsulation
print("----------------------------")
print("Change First Student Email")
print("----------------------------")
print(f"Old Email : {stu1.get_email()}")
stu1.set_email("mina.newemail@gmail.com")
print(f"New Change Mail: {stu1.get_email()}")
                
                