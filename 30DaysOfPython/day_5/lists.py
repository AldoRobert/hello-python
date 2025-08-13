fruits = ['banana', 'orange', 'mango', 'lemon']                     # list of fruits
vegetables = ['Tomato', 'Potato', 'Cabbage','Onion', 'Carrot']      # list of vegetables
animal_products = ['milk', 'meat', 'butter', 'yoghurt']             # list of animal products
web_techs = ['HTML', 'CSS', 'JS', 'React','Redux', 'Node', 'MongDB'] # list of web technologies
countries = ['Finland', 'Estonia', 'Denmark', 'Sweden', 'Norway']

# Print the lists and its length
print('Fruits:', fruits)
print('Number of fruits:', len(fruits))
print('Vegetables:', vegetables)
print('Number of vegetables:', len(vegetables))
print('Animal products:',animal_products)
print('Number of animal products:', len(animal_products))
print('Web technologies:', web_techs)
print('Number of web technologies:', len(web_techs))
print('Countries:', countries)
print('Number of countries:', len(countries))

lst = ['item1','item2','item3', 'item4', 'item5']
first_item, second_item, third_item ,*rest = lst
print(first_item)     # item1
print(second_item)    # item2
print(third_item)     # item3
#print(rest)           # ['item4', 'item5']


fruits = ['banana', 'orange', 'mango', 'lemon']
all_fruits = fruits[0:4] # it returns all the fruits
print(all_fruits)



# this will also give the same result as the one above
all_fruits = fruits[0:] # if we don't set where to stop it takes all the rest
orange_and_mango = fruits[1:3] # it does not include the first index
print(orange_and_mango)

orange_mango_lemon = fruits[1:]
orange_and_lemon = fruits[::2] # here we used a 3rd argument, step. It will take every 2cnd item - ['banana', 'mango']

fruits = ['banana', 'orange', 'mango', 'lemon']
all_fruits = fruits[-4:] # it returns all the fruits
print(all_fruits)

fruits = ['banana', 'orange', 'mango', 'lemon']
fruits.pop()
print(fruits)       # ['banana', 'orange', 'mango']

fruits.pop(0)
print(fruits)       # ['orange', 'mango']

fruits = ['banana', 'orange', 'mango', 'lemon']
print(fruits) 
fruits2=fruits.copy()
print(fruits2)

fruits.pop()
print(fruits)    
print(fruits2)

fruits = ['banana', 'orange', 'mango', 'lemon']
print(fruits)
print(sorted(fruits))   # ['banana', 'lemon', 'mango', 'orange']

#exercises

my_list2=list()
my_list=['1','a','v',4,5,'z']
print(len(my_list))

print(my_list[0])
print(my_list[3])
print(my_list[-1])

mixed_data_types=['aa', 48, 5.8, 230 ,'Married', 'Houston']
t_companies =['Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'] 
print(t_companies)
print(len(t_companies))

print(t_companies[0])
print(t_companies[len(t_companies)//2])
print(t_companies[-1])

t_companies[0]='AA'
print(t_companies)
#me quede en exercicio 11   terminarlo luego

t_companies.append('TESLA')
print(t_companies)

#12 Insert an IT company in the middle of the companies list

t_companies.insert(int(len(t_companies)/2),'Carolco')
print(t_companies)

#13
t_companies[1]=t_companies[1].upper()
print(t_companies)

#14
my_new_list=['#;  ']
t_companies=t_companies+my_new_list
print(t_companies)
t_companies.extend(my_new_list)
print(t_companies)

#15 Check if a certain company exists in the it_companies list.

my_new_cpny="Amazon"

index=t_companies.count(my_new_cpny)
print(index)
#16 Sort the list using sort() method
t_companies.sort()
print(t_companies)

#17 Reverse the list in descending order using reverse() method

t_companies.reverse()
print(t_companies)

#18 Slice out the first 3 companies from the list
print('{} {} {}' .format(t_companies[0],t_companies[1],t_companies[2]) )

#19 Slice out the last 3 companies from the list
print('{} {} {}' .format(t_companies[-1],t_companies[-2],t_companies[-3]) )