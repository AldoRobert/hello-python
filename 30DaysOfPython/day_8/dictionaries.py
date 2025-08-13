

#exercises

#1 Create an empty dictionary called dog

dog=dict()

#2 Add name, color, breed, legs, age to the dog dictionary

dog["name"]='puffy'
dog["color"]='White'
dog["breed"]=True
dog["legs"]=4
dog["age"]=10

print(dog)

#3 Create a student dictionary and add first_name, last_name, gender, age, marital status, skills, country, city and address as keys for the dictionary

student_dict={"first_name":'Aldo',"last_name":'Arias',"gender":'M',"age":12,"marital_status":'Married',"skills":['Programming','Backend','Frontend'],"country":'USA',"city":'Houston',"address":'9801 Meadowglen',}
print(student_dict)

student2_dict=dict()

student2_dict["first_name"]='Aldo'
student2_dict["last_name"]='Arias'
student2_dict["gender"]='M'
student2_dict["age"]=4
student2_dict["marital_status"]='Married'
student2_dict["skills"]=['Programming','Backend','Frontend']
student2_dict["country"]='USA'
student2_dict["city"]='Houston'
student2_dict["address"]='9801 Meadowglen'

print(student2_dict)

#4 Get the length of the student dictionary
print(len(student_dict))

#5 Get the value of skills and check the data type, it should be a list

print(type(student_dict['skills']))

#6 Modify the skills values by adding one or two skills

#student_dict['skills']=student_dict['skills']
my_new_skills_list=student_dict['skills']
print(my_new_skills_list)

my_new_skills_list.append('API')
my_new_skills_list.append('AI')

student_dict['skills']=my_new_skills_list
print(student_dict)
print(student_dict['skills'])






