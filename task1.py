try:
    file1=open('sample.txt','r')
    print("Reading file content:")
    content=file1.read()
    print(content)
except  FileNotFoundError:
    print("This file 'sample.txt' was not found")
finally:
    try:
        file1.close()
    except:
        pass