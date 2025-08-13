#1 Declare a function add_two_numbers. It takes two parameters and it returns a sum.

def add_two_numbers(par1, par2):
    return par1+par2

print(add_two_numbers(2,3))

#2 Area of a circle is calculated as follows: area = π x r x r. Write a function that calculates area_of_circle.

def area_of_circle (radius:int):
    return 3.14*radius**2

print(area_of_circle(3))

#3 Write a function called add_all_nums which takes arbitrary number of arguments and sums all the arguments. 
# Check if all the list items are number types. If not do give a reasonable feedback.

def add_all_nums(*params):

    sum:int=0
    _bool=True
    for item in params:
        if type(item)==int:
            # do the sum
            sum+=item
        else:
            #print message
            print("Incorrect value")
            _bool=False
    if _bool:        
     print ('The sum is: ',sum)


add_all_nums(1,2,5,4)

#4 Temperature in °C can be converted to °F using this formula: °F = (°C x 9/5) + 32. Write a function which converts °C to °F, convert_celsius_to-fahrenheit.

def convert_celsius_to_fahrenheit(celsius):

    return (celsius*9/5)+32

print(convert_celsius_to_fahrenheit(30))