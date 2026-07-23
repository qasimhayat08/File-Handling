from pathlib import Path
import os


def readfileandfolder():
  path = Path('')
  items = list(path.rglob('*'))
  for i, items in enumerate(items):
    print(f"{i + 1}. {items}")






# Creating A file
def createingfile():
    try:
        readfileandfolder()
        name = input("Enter your name:-")
        p = Path(name)
        if not p.exists():
           with open(p, "w") as fs:
              data = input("What do you want to write in your file:-")
              fs.write(data)
              print(f"Your file {name} is created successfully")
        else:
           print(f"Your file {name} is already exist")


    except Exception as err:
       print(f"An error Occured: {err}")








def readfile():
   try:
      readfileandfolder()
      name =  input("Which file do ypu want to read")
      p = Path(name)
      if p.exists() and p.is_file():
         with open(p, "r") as fs:
            data = fs.read
            print(data)
         print("File read Successfully")
      else:
         print("File is not Existed")  

   except Exception as err:
      print(f"An error occur: {err}")  






def updatefile():
    try:
     readfileandfolder()
     name = input("Which file do you want to update:-")
     p = Path(name)

     if p.exists() and p.is_file:
            print("Press 1 for changing the name of your file:-")
            print("Press 2 for overwriting the data of your file:-")
            print("Press 3 for appending some content in your file:-")

            res = int(input("Tell your Response"))

            if res == 1:

                name2 = input("Tell your file name:- ")
                p2 = Path (name2)
                p.rename(p2)  
            if res == 2:
                with open(p,'w') as fs:
                    data = input("Tell what you want to write this will overwrite the data:-  ")
                    fs.write(data)

            if res == 3:
                with open(p,'a') as fs:
                    data = input("Tell what you want to append:-  ")
                    fs.write(" ",data)
    except Exception as err:
     print(f"An error occure: {err}")   


# its not going onto the top





def deletefile():
    try:
        readfileandfolder()
        name = input("Which file u want to delete")
        p = Path(name)

        if p.exists() and p.is_file():
            os.remove(p)
            print("Your file remove successfully")
        else: 
            print("No file exist ")
    except Exception as err:
        print(f"an error occured as {err}")
      

print("Enter Press 1 for creating a file:-")
print("Enter press 2 for reading a file:-")
print("Enter press 3 for Updating a file a file:-")
print("Enter press 4 for Deleting a file a file:-")








check = int(input("Please Enter your Choice Please:-"))

if check == 1:
 createingfile()

if check == 2:
   readfile()

if check == 3:
   updatefile()
    
if check == 4:
   deletefile()   


