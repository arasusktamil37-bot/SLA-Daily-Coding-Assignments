#Create three functions for studying, exercising and playing. Execute them using three threads.

import threading
import time
def studying():
    for i in range(1, 4):
        print("Studying Python...")
        time.sleep(1)
def exercising():
    for i in range(1, 4):
        print("Doing Exercise...")
        time.sleep(1)
def playing():
    for i in range(1, 4):
        print("Playing Cricket...")
        time.sleep(1)
t1 = threading.Thread(target=studying)
t2 = threading.Thread(target=exercising)
t3 = threading.Thread(target=playing)

t1.start()
t2.start()
t3.start()
t1.join()
t2.join()
t3.join()

print("All activities completed!")

#Create three threads to simulate downloading three different files.

import threading
import time
def download_file(filename, duration):
    print(f"{filename} download started...")

    time.sleep(duration)

    print(f"{filename} downloaded successfully!")

t1 = threading.Thread(
    target=download_file,
    args=("Python.pdf", 3)
)

t2 = threading.Thread(
    target=download_file,
    args=("Java.mp4", 5)
)

t3 = threading.Thread(
    target=download_file,
    args=("Database.zip", 2)
)

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()

print("All files downloaded successfully!")

