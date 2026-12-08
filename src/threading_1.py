import threading
import time


def hello_thread(): 
    current = threading.current_thread()
    print(f"Python is currently running {current.name} thread(s)")
    time.sleep(1)


worker = threading.Thread(target=hello_thread)

worker.start()

total_threads = threading.active_count()
thread_name = threading.current_thread().name


print(f'Python is currently running {total_threads} thread(s)')
print(f'The current thread is {thread_name}')


worker.join()

