# Strings only
first_name = 'Asabeneh'
last_name = 'Yetayeh'
language = 'Python'
formated_string = 'I am %s %s. I teach %s' %(first_name, last_name, language)
print(formated_string)

# Strings  and numbers
radius = 10
pi = 3.14
area = pi * radius ** 2
formated_string = 'The area of circle with a radius %d is %.2f.' %(radius, area) # 2 refers the 2 significant digits after the point
print(formated_string)

#new format
first_name = 'Asabeneh'
last_name = 'Yetayeh'
language = 'Python'
formated_string = 'I am {} {}. I teach {}'.format(first_name, last_name, language)
print(formated_string)

a = 4
b = 3

print('{} + {} = {}'.format(a, b, a + b))
print('{} / {} = {:.2f}{}'.format(a, b, a / b,'  # limits it to two digits after decimal')) # limits it to two digits after decimal

#Slicing Python Strings
language = 'Python'
first_three = language[0:3] # starts at zero index and up to 3 but not include 3

print(first_three)

challenge = 'thirty days of python'
print(challenge.count('y')) # 3
print(challenge.count('y', 7, 16)) # 1, 

challenge = 'thirty days of pythoonnn'
print(challenge.strip('noth')) # 'irty days of py'

challenge = 'thirty days of python'
print(challenge.split()) # ['thirty', 'days', 'of', 'python']
#exercises

#1 Concatenate the string 'Thirty', 'Days', 'Of', 'Python' to a single string, 'Thirty Days Of Python'.

print('{} {} {} {}' .format('Thirty', 'Days', 'Of', 'Python'))
print('{} {} {}' .format('Coding', 'For', 'All'))
company='Coding For All'
print(company)
print(len(company))
print(company.upper())
print(company.lower())

print(company.capitalize())
print(company.title())
print(company.swapcase())

text='Coding For All'
print(text.split()[0])  #Exercise 9
print(company.count('Coding'))

print(company.replace('Coding','Python'))
text='Python for Everyone'
print(text.replace('Everyone','All'))

print(text.split(' '))

companies='Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon'
print(companies.split(','))

text='Coding For All'
print(text[0])
print(text[-1])
print(text[10])

my_str='Python For Everyone'

my_list=my_str.split()
acronym=my_list[0][0:1]+my_list[1][0:1]+my_list[2][0:1]

print(acronym)
my_str='Coding For All'
my_index=my_str.find('C',0)
print (my_index)

my_index=my_str.find('F',0)
print (my_index)

my_str='Coding For All People'
my_index=my_str.rfind('l',0)
print (my_index)

my_str='You cannot end a sentence with because because because is a conjunction'
my_search_text='because because because'
my_index=my_str.index(my_search_text)
length=len(my_search_text)
my_new_text=my_str[my_index:my_index+length+1]
print (my_new_text)

#26
my_str='You cannot end a sentence with because because because is a conjunction'
index=my_str.find('because')
print(index)