'''def even_or_odd(num):
    """this function finds even """
    if num%2==0:
        print("the number is even")
    else:
        print("the number is odd")
even_or_odd(25)'''
#function with multiple parameters
'''def add(a,b):
    return a+b
result= add(5,5)
print(result)'''
'''def greet(name):
    print(f"hello{name}")
greet("krish")'''
##positional arguments
'''def print_numbers(*args):
    for numbers in args:
        print(numbers)
print_numbers(1,2,3,4,5,6,7,8,9,"args")'''


#keyword arguments
'''def print_details(**kwargs):
    for key,value in kwargs.items():
        print(f"{key}:{value}")
print_details(name="bhavani",age="20",country="India") '''

'''def print_details(*args,**kwargs):
    for val in args:
        print(f" positional argument:{val}")
    for key,value in kwargs.items():
        print(f"{key}:{value}")
print_details(1,2,3,4,name="bhavani",age="20",country="India")'''
'''#return multiple parameters
def multiply(a,b):
    return a*b,a
multiply(2,3)'''

'''def convert_temparature(temp,unit):
    """This function converts temparature between celsius and fahrenheit"""
    if unit=='c':
        return temp *9/5 +32
    elif unit=="F":
        return(temp-32)*5/9
    else:
        return None
    
print(convert_temparature(25,'c'))
print(convert_temparature(77,'F'))'''

#password strenght checker
'''def is_strong_password(password):
    """This function check if the password is strong or not"""
    if len(password)<8:
        return False
    if not any(char . isdigit()for char in password):
        return False
    if not any(char .islower()for char in password):
        return False
    if not any(char.isupper()for char in password):
        return False
    if not any(char in '!@#$^&*()_+' for char in password):
        return False
    return True
#calling the function
print(is_strong_password("WeakPwd"))
print(is_strong_password("str0ngPwd!"))'''

#calculate the total cost of items in a shopping cart
'''def calculate_total_cost(cart):
    total_cost=0
    for item in cart:
        total_cost+=item['price']*item['quantity']
    return total_cost
#example cart data
cart=[
    {'name':'apple',"price":4,"quantity":4},
    {'name':'banana','price':4,'quantity':6},
    {"name":"orange","price":6,"quantity":8}
    ]
##calling the function
total_cost=calculate_total_cost(cart)
print(total_cost)'''

#check if a string is palindrome
'''def is_palindrome(s):
    s=s.lower().replace(" ","")
    return s==s[::-1]
         
print(is_palindrome("a man a plan a canal panama"))
print(is_palindrome("hello"))'''

'''#calculate the factorial of a number using recursion
def factorial(n):
    if n==0:
         return 1
    else:
        return n*factorial(n-1)
print(factorial(6)) '''
#A function to read A file and count the frequency of each word
'''def count_word_frequency(file_path):
    word_count={}
    with open(file_path,'r') as file:
        for line in file:
            words=line.split()
            for word in words:
                word=word.lower().strip('.,!?;:"\'')
                word_count[word]=word_count.get(word,0)+1
    return word_count
file path='sample.txt'
print(word_frequency)'''
#validate email address
'''import re
def is_valid_email(email):
    pattern=r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9]+\.[a-zA-Z0-9-.]+$'
    return re.match(pattern,email)is not None
#calling the function
print(is_valid_email("test@example.com"))
print(is_valid_email("invalid-email"))'''
'''addition1=lambda  x,y,z:x+y+z
addition1(1,5,6)'''
#map()
numbers=[1,2,3,4,5,6]
def square(numbers):
    return numbers**2
square(2)
    



            
            
        






    
