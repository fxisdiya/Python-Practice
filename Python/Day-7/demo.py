import threading

shared_counter = 0
counter_lock = threading.Lock()


def increment_counter():
    global shared_counter
    for _ in range(100000):
        counter_lock.acquire() 
        shared_counter += 1
        counter_lock.release() 


threads = []
for _ in range(5):
    thread = threading.Thread(target=increment_counter)
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

print(f"Final counter value: {shared_counter}")