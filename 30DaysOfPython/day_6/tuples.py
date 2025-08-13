

fruits = ('banana', 'orange', 'mango', 'lemon')
vegetables = ('Tomato', 'Potato', 'Cabbage','Onion', 'Carrot')
fruits_and_vegetables = fruits + vegetables
print(fruits_and_vegetables)

numbers=(1,2,3,4)
fruits_and_vegetables_number=fruits_and_vegetables+numbers
print(fruits_and_vegetables_number)

#exercises

my_tuple=()
my_tuple=tuple()
my_family=('Ma','My')
my_siblings=('Ro','Al')
print(my_family)
print(my_siblings)
my_new_family=my_family+my_siblings

print(my_new_family)
print(len(my_new_family))

my_family_list=list(my_family)

my_family_list.append('Ni')
my_family_list.append('Ald')

my_new_family2=tuple(my_family_list)+my_siblings

print(my_new_family2)

#terminar exercises level 2
#1 Unpack siblings and parents from family_members

my_new_siblings= tuple()

my_parents=(my_new_family2[2],my_new_family2[3])
print(my_parents)

my_new_siblings=(my_new_family2[0],my_new_family2[1])
print(my_new_siblings)

#2 Create fruits, vegetables and animal products tuples. Join the three tuples and assign it to a variable called food_stuff_tp.

fruits=('Banana','mango','lemon')
vegetables=('Tomato', 'Potato', 'Cabbage','Onion')
animal_products=('milk', 'meat', 'butter', 'yoghurt')

food_stuff_tp=fruits+vegetables+animal_products
print(food_stuff_tp)

#3 Change the about food_stuff_tp tuple to a food_stuff_lt list

my_list=list(food_stuff_tp)

print(my_list)

#4 Slice out the middle item or items from the food_stuff_tp tuple or food_stuff_lt list.
_my_middle_item=food_stuff_tp[int(len(food_stuff_tp)//2)]
print(_my_middle_item)

#5 Slice out the first three items and the last three items from food_staff_lt list

my_first_three_item=my_list[0:3]
print(my_first_three_item)

my_last_three_item=my_list[-4:-1]
print(my_last_three_item)

#6 Delete the food_staff_tp tuple completely
del food_stuff_tp

#print(food_stuff_tp)

#7 Check if an item exists in tuple:

nordic_countries = ('Denmark', 'Finland','Iceland', 'Norway', 'Sweden')

print(nordic_countries.count('Estonia'))
print(nordic_countries.count('Iceland'))
