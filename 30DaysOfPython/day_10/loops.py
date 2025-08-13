person = {
    'first_name':'Asabeneh',
    'last_name':'Yetayeh',
    'age':250,
    'country':'Finland',
    'is_marred':True,
    'skills':['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address':{
        'street':'Space street',
        'zipcode':'02210'
    }
}
for key in person:
    print(key)

for  value in person.items():
    print( value) # this way we get both keys and values printed out


for  value in person['skills']:
   print( value) 

   numbers = (0,1,2,3,4,5)
for number in numbers:
    print(number)
    if number == 3:
        continue
    print('Next number should be ', number + 1) if number != 5 else print("loop's end") # for short hand conditions need both if and else statements
print('outside the loop')

#Exercises

#1 Iterate 0 to 10 using for loop, do the same using while loop.

for index in list(range(0,11)):
    print (index)

index=0

while index<11:
    print (index)
    index+=1

#2 Iterate 10 to 0 using for loop, do the same using while loop.

for index in list(range(11,0,-1)):
    print (index)


index=10
while index>=0:
    print (index)
    index-=1

#3 Write a loop that makes seven calls to print(), so we get on the output the following triangle:

index=0
value='#'
while index<7:
    print (value)
    value=value+"#"
    index+=1
    
#4 Use nested loops to create the following:
max=8
value=''
for index in list(range(0,max)):
 for ind in list(range(0,max)):
    value=value+'# '
 print(value) 
 value=''  

 #5 Print the following pattern:

 for index in list(range(0,11)):
    #index**=2
    print('{} x {} = {}'.format(index,index, index**2))

#6 Iterate through the list, ['Python', 'Numpy','Pandas','Django', 'Flask'] using a for loop and print out the items.

my_list=['Python', 'Numpy','Pandas','Django', 'Flask']

for item in my_list:
    print(item)
 
 #7 Use for loop to iterate from 0 to 100 and print only even numbers

for index in list(range(0,101)):
    if index%2==1:
        print (index)
    else:
        continue  
#8 Use for loop to iterate from 0 to 100 and print only odd numbers
for index in list(range(0,101)):
    if index%2==0:
        print (index)
    else:
        continue  