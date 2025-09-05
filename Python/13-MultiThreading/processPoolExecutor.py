'''MultiProcessing with ProcessPoolExecutor'''

from concurrent.futures import ProcessPoolExecutor

import time

def square_num (number):
    # time.sleep(1.2)
    return f"Square:{number**2}"

numbers = [1,2,4,5,9,8,56,42,12,13,15]
t = time.time()
if __name__ == "__main__":

    with ProcessPoolExecutor(max_workers=3) as executor:
        results = executor.map(square_num,numbers)
    
    for result in results:
        time.sleep(1.5)
        print(result)
end = time.time()-t
print(f"TimeTaken: {end}")