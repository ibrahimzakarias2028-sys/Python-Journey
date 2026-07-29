# Topic: Decorators in Python
# Goal: Create a decorator to measure the execution time of any function.
# Learning outcome: Understood how functions can be passed as arguments and wrapped inside nested functions.

from time import time

def speed_test(func):
    def nasted():
        start = time()
        func()
        end = time()
        print(f"Function Running Time Is:{end - start}")
    return nasted

@speed_test
def counter():
    for num in range(1,2000):
        print(num)

counter()


