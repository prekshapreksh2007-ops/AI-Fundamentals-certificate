def decorator(func):
    def wrapper():
        func()
        print("The function has ended")
    return wrapper

def hello():
    print("These are the line of function being executed")

hello_var = decorator(hello)
hello_var()