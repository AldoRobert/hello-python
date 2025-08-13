
#1 Get user input using input(“Enter your age: ”). If user is 18 or older, give feedback: You are old enough to drive.
#  If below 18 give feedback to wait for the missing amount of years. Output:

'''

age =int(input("Enter your age: "))


if age>18:
    print('You are old enough to learn to drive.')
else:
    diff=18-age
    print('You need {} more years to learn to drive.'  .format(diff))
    
'''
    #2 Compare the values of my_age and your_age using if … else. Who is older (me or you)? Use input(“Enter your age: ”) 
    # to get the age as input. You can use a nested condition to print 'year' for 1 year difference in age, 'years' for bigger differences, 
    # and a custom text if my_age = your_age. Output:

 
your_age =int(input("Enter your age: "))
my_age=48

if my_age>your_age:
  diff=your_age-my_age

  #if diff=-1 or diff=

