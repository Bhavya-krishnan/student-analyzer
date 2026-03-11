def display(num):
    print("number enteed is : ",num)
def even_odd(num):
    if num%2==0:
        print("number is even")
    else:
        print("number is odd")
def square_calculate(num):
    square=num**2
    print("square of the number is:  ",square)
def cube_calculate(num):
    cube=num**3
    print("cube of the number is:  ",cube)    
def main():
    num=int(input("enter the number:  "))
    display(num)
    even_odd(num)
    square_calculate(num)
    cube_calculate(num)
main()    
