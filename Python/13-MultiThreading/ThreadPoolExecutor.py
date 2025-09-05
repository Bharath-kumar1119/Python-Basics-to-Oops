###multiThreading with Thread Pool Executor

from concurrent.futures import ThreadPoolExecutor
import time

def print_num(number):
    # time.sleep(1)
    return f"Number :{number}"

numbers = [1,2,4,8,9,5,6,3]

StartedTime = time.time() 

with ThreadPoolExecutor(max_workers=3) as executor:
    results = executor.map(print_num,numbers)

for result in results:
    time.sleep(1)
    print(result)

endedTime = time.time()-StartedTime
print(f"TimeTaken :{endedTime}")