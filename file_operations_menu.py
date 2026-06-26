import os
while True:
    print("\n----FILE OPERATIONS MENU----")
    print("1. Create/Write File")
    print("2. Read File")
    print("3. Delete File")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        filename = input("Enter file name: ")
        try:
            with open(filename, "w") as file:
                data = input("Enter the text to write: ")
                file.write(data)
            print("File created and data written successfully.")
        except Exception as e:
            print("Error: ", e)

    elif choice == "2":
        filename = input("Enter the file name to read: ")
        try:
            with open(filename, "r") as file:
                print("\n---- File Content ----")
                print(file.read())
                print("-----------------")
        except FileNotFoundError:
            print("Error: File does not exist. ")
        except PermissionError:
            print("Error: Permission denied. ")
        except Exception as e:
            print("An unexpected error occured: ", e)

    elif choice == "3":
        filename = input("Enter the file name to delete: ")

        try:
            os.remove(filename)
            print("File deleted successfully.")
        except FileNotFoundError:
            print("Error: File does not exist.")
        except PermissionError:
            print("Error: Permission denied.")
        except Exception as e:
            print("An exception error occured: ", e)
    elif choice == "4":
        print("Exiting the program... ")
        break
    else:
        print("Invalid choice! Please enter 1, 2, or 3.")