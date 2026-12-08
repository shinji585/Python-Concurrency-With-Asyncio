import threading
import time


def print_fb(number: int) -> None:
    def fib(n: int) -> int:
        if n == 1:
            return 0
        elif n == 2:
            return 1
        else:
            return fib(n - 1) + fib(n - 2)

    print(f"fib({number}) is {fib(number)}")


def fibs_with_threading():
    worker1 = threading.Thread(target=print_fb, args=(40,))
    worker2 = threading.Thread(target=print_fb, args=(41,))

    worker1.start()
    worker2.start()

    worker1.join()
    worker2.join()


start = time.time()

fibs_with_threading()
end = time.time()


print(f"Completed in {end - start:.4f} seconds")
