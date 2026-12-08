import threading
import time
from urllib.request import Request, urlopen


def read_example() -> None:
    req = Request(
        "https://www.example.com",
        headers={"User-Agent": "request/1.0 (youremail@gmail.com)"},
    )
    response = urlopen(req)

    print(response.status)


work1 = threading.Thread(target=read_example)
work2 = threading.Thread(target=read_example)

thread_start = time.time()

work1.start()
work2.start()

print("All threads running")

work1.join()
work2.join()

thread_end = time.time()

print(f"Running synchronously took {thread_end - thread_start:.4f} seconds")
