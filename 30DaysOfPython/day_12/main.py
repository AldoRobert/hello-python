# main.py file
from mymodule import generate_full_name as fullname, sum_two_nums as total, person as p, gravity as g
import os
from statistics import * # importing all the statistics modules

import string,random
from random import random as rand, randint

print(fullname('Asabneh','Yetayeh'))
#print(total(1, 9))
mass = 100
weight = mass * g
print(weight)
print(p)
print(p['firstname'])

# Creating a directory
#os.mkdir('directory_name')
# Changing the current directory
#os.chdir('path')
# Getting current working directory
#print(os.getcwd())
# Removing directory
#os.rmdir()
ages = [20, 20, 4, 24, 25, 22, 26, 20, 23, 22, 26]
print(mean(ages))       # ~22.9
print(median(ages))     # 23
print(mode(ages))       # 20
print(stdev(ages))      # ~2.3

#exercises

#1 Write a function which generates a six digit/character random_user_id.

def random_user_id():
    length=6
    letters=string.ascii_letters
    value=random.choices(letters,k=length)
    return ''.join(value)

print(random_user_id())

#2 Modify the previous task. Declare a function named user_id_gen_by_user. It doesn’t take any parameters but it takes two inputs using input(). 
# One of the inputs is the number of characters and the second input is the number of IDs which are supposed to be generated.

def random_user_id():
    length=int(input('Enter number of characters: '))
    ids=int(input('Enter the number of IDs: '))
    letters=string.ascii_letters+string.digits   

    retr_value:str=''
    for index in list(range(0,ids)):
       value=random.choices(letters,k=length)
       retr_value=retr_value+''.join(value)+'\n'


    return retr_value

#print(random_user_id())

#3 Write a function named rgb_color_gen. It will generate rgb colors (3 values ranging from 0 to 255 each).

def rgb_color_gen():
    color1=randint(1,255)
    color2=randint(1,255)
    color3=randint(1,255)

    return 'rgb({},{},{})' .format(color1,color2,color3)

print(rgb_color_gen())

#level 2
#1 Write a function list_of_hexa_colors which returns any number of hexadecimal colors in an array (six hexadecimal numbers written after #. 
# Hexadecimal numeral system is made out of 16 symbols, 0-9 and first 6 letters of the alphabet, a-f. Check the task 6 for output examples).

def list_of_hexa_colors():
    letters=string.digits+'a'+'b'+'c'+'d'+'e'+'f'    
    retr_value:str='#'    

    value=random.choices(letters,k=6)
    retr_value=retr_value+''.join(value)
    return retr_value

print(list_of_hexa_colors())

#2 Write a function list_of_rgb_colors which returns any number of RGB colors in an array.

def list_of_rgb_colors(value:str,value2:int):
    values=list()
    if value=='hexa':
      for index in list(range(0,value2)):
        values.append(list_of_hexa_colors())
    elif value=='rgb':
        for index in list(range(0,value2)):
         values.append(rgb_color_gen())

    return values

print(list_of_rgb_colors('rgb',3))
print(list_of_rgb_colors('hexa',3))
print(list_of_rgb_colors('hexa',1))