### MultiThreading
## When to use Threading?
## I/O bound tasks: Tasks that are spend more time waitinf for I/O operations(eg. file Operations, network requests)
## Concurrent Execution: When you want to improve the throughput of your application by performing multiple operations concurrently.

import threading
import time

def print_num():
    for i in range(5):
        time.sleep(2)
        print(f"number:{i}\n")

def print_letters():
    for letter in "abcde":
        time.sleep(2)
        print(f"letter:{letter}\n")

# print_num()
# print_letters()

'''Create Two Threads'''

t1 = threading.Thread(target=print_num)
t2 = threading.Thread(target=print_letters)


started_time  = time.time()

'''Start Thread'''

t1.start()
t2.start()

'''Wait for Threads to complete'''

t1.join()
t2.join()


finished_time =time.time()-started_time
print(f"Time Taken: {finished_time}")