#Day 2 - Variables, Builtin Functions  

#~~40 Min


# Variables in Python
first_name = 'Asabeneh'
last_name = 'Yetayeh'
country = 'Finland'
city = 'Helsinki'
age = 250
is_married = True
skills = ['HTML', 'CSS', 'JS', 'React', 'Python']
person_info = {
   'firstname':'Asabeneh',
   'lastname':'Yetayeh',
   'country':'Finland',
   'city':'Helsinki'
   }

   # Printing the values stored in the variables

print('First name:', first_name)
print('First name length:', len(first_name))
print('Last name: ', last_name)
print('Last name length: ', len(last_name))
print('Country: ', country)
print('City: ', city)
print('Age: ', age)
print('Married: ', is_married)
print('Skills: ', skills)
print('Person information: ', person_info)

#Declaring Multiple Variable in a Line

first_name, last_name, country, age, is_married = 'Asabeneh', 'Yetayeh', 'Helsink', 250, True

print(first_name, last_name, country, age, is_married)
print('First name:', first_name)
print('Last name: ', last_name)
print('Country: ', country)
print('Age: ', age)
print('Married: ', is_married)

'''
first_name = input('What is your name: ')
age = input('How old are you? ')

print(first_name)
print(age)
'''

#Checking Data types and Casting
# Different python data types
# Let's declare variables with various data types

first_name = 'Asabeneh'     # str
last_name = 'Yetayeh'       # str
country = 'Finland'         # str
city= 'Helsinki'            # str
age = 250                   # int, it is not my real age, don't worry about it

# Printing out types
print(type('Asabeneh'))          # str
print(type(first_name))          # str
print(type(10))                  # int
print(type(3.14))                # float
print(type(1 + 1j))              # complex
print(type(True))                # bool
print(type([1, 2, 3, 4]))        # list
print(type({'name':'Asabeneh'})) # dict
print(type((1,2)))               # tuple
print(type(zip([1,2],[3,4])))    # zip

# int to float
num_int = 10
print('num_int',num_int)         # 10
num_float = float(num_int)
print('num_float:', num_float)   # 10.0

# float to int
gravity = 9.81
print(gravity)
print(int(gravity))             # 9

# str to list
first_name = 'Asabeneh'
print(first_name)               # 'Asabeneh'
first_name_to_list = list(first_name)
print(first_name_to_list)            # ['A', 's', 'a', 'b', 'e', 'n', 'e', 'h']

my_list_aa=(first_name)
print (my_list_aa)

#Exercises: Level 1

comments='Day 2: 30 Days of python programming'
print(comments)

first_name='aldo'

year=2025
print(year)

is_married=True
print(is_married)

name, lastname, age, married, country='Aldo', 'Arias', 48, True, "Cuba"

#Exercises: Level 2

print(type(first_name))
print(len(first_name))

num_one=5
num_two=4
total=num_one+num_two

print(total)

diff =num_one-num_two
print(diff)

division=num_one/num_two
print(division)

remainder=num_two % num_one
print(remainder)
1
exp=num_one ** num_two
print(exp)

floor_division= num_one//num_two
print(floor_division)

radius=30
area_of_circle=3.14*(radius**2)
print(area_of_circle)

circum_of_circle=2* 3.14*radius
print(circum_of_circle)

input_radius=input('Enter the radius? ')

area=3.14*(int(input_radius)**2)

print("The area is:",area)
