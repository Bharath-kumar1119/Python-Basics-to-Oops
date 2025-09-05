'''Process that runs in parallel
CPU-Bound Tasks-Tasks that are heavy on CPU usage(eg., Mathematical Computation)
Parallel execution - Multiple Cores of the CPU'''

import multiprocessing

import multiprocessing.process
import time

def square_numbers():
    for i in range(5):
        time.sleep(1)
        print(f"Square: {i**2}")

def cube_numbers():
    for i in range(5):
        time.sleep(1.5)
        print(f"Cube: {i**3}")

if __name__ == "__main__":

    #create 2 process
    p1 = multiprocessing.Process(target=square_numbers)
    p2 = multiprocessing.Process(target=cube_numbers)

    started_time = time.time()

#start Process
    p1.start()
    p2.start()

#wait for till the process end

    p1.join()
    p2.join()

    finished_time = time.time() - started_time
    print(f"Time Taken: {finished_time}")
