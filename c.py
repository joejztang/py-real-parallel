import threading
import time
import random

from concurrent.futures import ThreadPoolExecutor, InterpreterPoolExecutor

# A function to be executed by each thread
def worker_function(thread_id, delay_min, delay_max):
    """
    Simulates a task that takes a random amount of time to complete.
    """
    start = time.time()
    delay = random.uniform(delay_min, delay_max)
    print(f"Thread {thread_id}: Starting task (simulated delay: {delay:.2f}s)")
    time.sleep(delay)
    end = time.time()
    print(f"Thread {thread_id}: Task completed, it took {end-start:.2f}s")

def cpu_bound_task(seed):
    start = time.time()
    sum(1 for _ in range(10**seed))
    end = time.time()

    print(f"seed is {seed} finished in {end-start:.2f} seconds")


if __name__ == "foobar":
    num_threads = 5
    threads = []

    print("Main thread: Starting multithreading test...")
    start = time.time()

    # Create and start multiple threads
    for i in range(num_threads):
        thread_id = i + 1
        # Pass arguments to the worker function using 'args'
        t = threading.Thread(target=worker_function, args=(thread_id, 1, 3))
        threads.append(t)
        t.start()  # Start the thread

    # Wait for all threads to complete
    for t in threads:
        t.join()  # Block until the thread completes

    end = time.time()
    print(f"Main thread: All threads have completed. Multithreading test finished. it took {end-start:.2f}s")



if __name__ == "__main__":
    thread_num = 10

    print("Main thread: Starting multithreading test...")
    start = time.time()

    # NOTE: this is to see cpu stress real time
    with InterpreterPoolExecutor() as tpe:
        for _ in range(thread_num):
            tpe.submit(cpu_bound_task, 8)

    end = time.time()
    print(f"Main thread: All threads have completed. Multithreading test finished. it took {end-start:.2f}s")
