# Write a program to handle file open/close and read/write functionality using Exception handling.

try:
    file=open("file.txt","r")
    print(file.read())
    file.close()
except Exception as e:
    print(e)
finally:
    print("File is closed")
