#project - CRUD operations
from pathlib import Path
def readfileandfolder():
    p = Path('')
    items = list(p.rglob('*'))
    for index , file in enumerate(items):
        print(f'{index + 1} - {file}')

def create_file():
    readfileandfolder()
    #C:\Users\H-P\AppData\Local\Programs\Python\Python314\Lib\pathlib\__init__.py). Did you mean: 'Path'?

    file_name = input('enter name of your file :')
    p = Path(file_name)
    p.touch()
    if p.exists():
        print('FILE ALREADY exists')
    else:
        with open(file_name,'w') as file:
            content =input('enter your content:')
            file.write(content)
            print('FILE ADDED!')
    print('FILE CREATEDED SUCCESFULLY')


print("print 1 for creating a file")
print("press 2 for reading a file")
print("press 3 for updating a file")
print("press 4 for deleting a file")

option = int(input("enter your choice : "))
if option ==1:
    create_file()

def read_file():
    readfileandfolder()
    file_name = input('enter your name of your file: ')
    if p.exists():
        with open(file_name,'r') as file:
            print(file.read())
    else:
        print('FILE NOT FOUND!')
        
    

print("print 1 for creating a file")
print("press 2 for reading a file")
print("press 3 for updating a file")
print("press 4 for deleting a file")

option = int(input('enter your choice :'))
if option == 1:
    create_file()
if option == 2:
    read_file()


def update_file():
    try:
        readfileandfolder()
        file_name = input('enter name of your file :')
        p = Path(file_name)
        if p.exists():
            print('press 1 to overwrite the content')
            print('press 2 to appened new content')

            option = int(input('enter your choice for updating a file:'))
            if option == 1:
                with open(file_name,'w') as file:
                    content = input('enter your content :')
                    file.write(content)
                    print('CONTANT CHANGED...')

            elif option == 2:
                with open(file_name,'w') as file:
                    content = input('enter your content :')
                    file.write(content)
                    print('CONTANT CHANGED...')

            else:
                print("INVALID INPUT")

    except Exception as e:
        print(e)
        


def delete_file():
    try:
        pass 
        readfileandfolder()
        file_name = input('enter name of your file :')
        p = Path(file_name)
        if p.exists():
            os.remove(p) 
            print("FILE DELETED")
        else:
            print('FILE DOES NOT EXISTS!!')
    

def file_name():
    readfileandfolder()
    file_name = input("enter your file name:")
    p.path(file_name)
    if p.exists():   
        new_file = input('enter new name of your file')
        p.rename(new_file)
        print('FILE RENAMED!')
    else:
        print('FILE NOT FOUND')


def create_file_in_folder():
     file_name = input("enter your file name:")
    p.path(file_name)
    if p.exists():
        print("FILE ALREADY EXIXISTS!")
    else:
        pass 



while True:

    print("print 1 for creating a file")
    print("press 2 for reading a file")
    print("press 3 for updating a file")
    print("press 4 for deleting a file")
    print("press  5 for renameing a file")
    print("press 6 for creating a folder")
    print("press 7 for delete a folder")
    print("press 0 for break a loop")
    option = int(input('enter your choice :'))
    if option == 1:
        create_file()
    if option == 2:
        read_file()
    if option == 3:
        update_file()
    if option == 4:
        delete_file()
    if option == 5:
        rename_file()
    if option == 6:
        create_folder()
    if option == 7:
        delete_folder()
    if option == 0:
        break

def create_folder():
    pass
def create_folder():
    readfileandfolder()
    folder_name = input('enter name of your folder: ')
    p = Path(folder_name)
    if p.exists():
        print('FOLDER ALREADY EXISTS')
    else:
        p.mkdir(folder_name)
        print('FOLDER CREATED!')
        

