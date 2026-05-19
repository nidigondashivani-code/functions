def check_out(*prices,**info):
    total=sum(prices)
    print("Total price :",total)
    for key,value in info.items():
        print(f"{key} : {value}")
check_out(100,200,300,name="Shivani",payment_mode="UPI")


def marks(*subjects):
    total=sum(subjects)/len(subjects)
    print("Total Average  marks:",total)
marks(85,90,95)

def student_info(*subjects,**info):
    total=sum(subjects)/len(subjects)
    print("Total Average  marks:",total)
    for key,value in info.items():
        print(f"{key} : {value}")
student_info(85,90,95,name="Shivani",age=20,grade="A",section="B")

def prodeucts(*product_names,**metadata):
    print("Products:")
    for product in product_names:
        print(product)

    print("Metadata:")
    for key,value in metadata.items():
        print(f"{key} : {value}")
prodeucts("Laptop","Smartphone","Headphones",category="Electronics",brand="TechBrand",warranty="2 years")


#pure functions
def double_list(numbers):
    return [num*2 for num in numbers]
print(double_list([1,2,3,4,5]))


def temperature_conversions(temperature):
    celsius=(temperature-32)*5.0/9.0
    fahrenheit=(temperature*9.0/5.0)+32
    return f"Celsius: {celsius}, Fahrenheit: {fahrenheit}"

print(temperature_conversions(32))  


def even_odd(number):
    if number%2==0:
        return "Even"
    else:
        return "Odd"
number=int(input("Enter a number:"))
print(even_odd(number))


def sum_average(marks):
    total = sum(marks)
    average = total / len(marks)

    return total, average

s, a = sum_average([80, 90, 70, 60])

print("Sum:", s)
print("Average:", a)


def division(dividend, divisor):
    quotient = dividend // divisor
    remainder = dividend % divisor

    return quotient, remainder

q, r = division(10, 3)

print("Quotient:", q)
print("Remainder:", r)


def square_cube(num):
    square = num ** 2
    cube = num ** 3

    return square, cube

s, c = square_cube(4)

print("Square:", s)
print("Cube:", c)

def sum_n(n):
    if n == 1:
        return 1

    return n + sum_n(n - 1)

print(sum_n(5))


def print_numbers(n):
    if n == 0:
        return

    print(n)
    print_numbers(n - 1)

print_numbers(5)



def power(x, n):
    if n == 0:
        return 1

    return x * power(x, n - 1)

print(power(2, 3))