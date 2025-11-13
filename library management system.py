import pickle
import os

def add_newbook():
    title = input('Enter the title name: ')
    authorname = input("Enter the author name: ")
    booknumber = int(input("Enter the book number: "))
    newbook = {"title": title, "author name": authorname, "booknumber": booknumber}

    with open("library.dat", "ab") as f:
        pickle.dump(newbook, f)
    print("Book added successfully!\n")


def display_book():
    if not os.path.exists("library.dat"):
        print("No file found!\n")
        return

    with open("library.dat", "rb") as f:
        print("\n--- Library Books ---")
        while True:
            try:
                newbook = pickle.load(f)
                print(f"Title: {newbook['title']}")
                print(f"Author: {newbook['author name']}")
                print(f"Book Number: {newbook['booknumber']}\n")
            except EOFError:
                break


def search_book(r):
    if not os.path.exists("library.dat"):
        print("No books found!\n")
        return

    found = False
    with open("library.dat", "rb") as f:
        while True:
            try:
                rec = pickle.load(f)
                if rec["booknumber"] == r:
                    print("\nBook found:")
                    print(f"Title: {rec['title']}")
                    print(f"Author: {rec['author name']}")
                    print(f"Book Number: {rec['booknumber']}\n")
                    found = True
                    break
            except EOFError:
                break

    if not found:
        print("Book not found.\n")


def deleteRec(book_title):
    if not os.path.exists("library.dat"):
        print("No books found!\n")
        return

    reclst = []
    with open("library.dat", "rb") as f:
        while True:
            try:
                rec = pickle.load(f)
                reclst.append(rec)
            except EOFError:
                break

    deleted = False
    with open("library.dat", "wb") as f:
        for x in reclst:
            if x["title"].lower() != book_title.lower():
                pickle.dump(x, f)
            else:
                deleted = True

    if deleted:
        print("Book deleted successfully.\n")
    else:
        print("Book not found.\n")
def add_user():
    name=  input("enter the name:")
    phoneno= int(input("enter the number:"))
    email = input("Enter email: ")
    user = {"name": name, "phoneno": phoneno, "email": email}

    with open("user.dat", "ab") as f:
        pickle.dump(user, f)
    print("user name added successfully!\n")

def display_user():
     
    if not os.path.exists("user.dat"):
        print("No user found!\n")
        return

    with open("user.dat", "rb") as f:
        print("user details is ")
        while True:
            try:
                user = pickle.load(f)
                print(f"name: {user['name']}")
                print(f"phoneno: {user['phoneno']}")
                print(f"email: {user['email']}\n")
            except EOFError:
                break
            
def search_user(s):
    if not os.path.exists("user.dat"):
        print("No user is found!\n")
        return

    found = False
    with open("user.dat", "rb") as f:
        while True:
            try:
                user = pickle.load(f)
                if user["phoneno"] == s:
                    print("\n User found:")
                    print(f"name: {user['name']}")
                    print(f"Phoneno: {user['phoneno']}")
                    print(f"Email: {user['email']}\n")
                    found = True
                    break
            except EOFError:
                break

    if not found:
        print("User not found.\n")

def delete(user_title):
    if not os.path.exists("user.dat"):
        print("no user found\n")
        return
    
    reclst= []
    with open("user.dat","rb") as f:
      while True:
        try:
            rec= pickle.load(f)
            reclst.append(rec)
        except EOFError:
              break
        
    deleted= False
    with open ("user.dat","wb") as f:
        for x in reclst:
            if x["user"].lower()!=user_title.lower():
                pickle.dump(x,f)
            else:
                 deleted= True
                 
    if deleted:
        print("user deleted successfully.\n")
    else:
        print("user not found.\n")   
    
def borrow_book():
    if not os.path.exists ("library.dat") or not os.path.exists("user.dat"):
        print("user and book must exit to borrow\n")
        return
    phoneno= int(input("enter the user's phone number:"))
    user=search_user(phoneno)
    if not user:
        printf("user not exits\n")
        return
    booknumber= int(input("enter the book to borrow;"))
    book = search_book("booknumber")
    if not book:
        return
    borrow_record = {
        "booknumber": book["booknumber"],
        "title": book["title"],
        "username": user["name"],
        "phoneno": user["phoneno"]
    }

    with open("borrow.dat", "ab") as f:
        pickle.dump(borrow_record, f)

    print(f"\n'{book['title']}' borrowed successfully by {user['name']}!\n")


def display_borrowed_books():
    if not os.path.exists("borrow.dat"):
        print("No borrowed books found!\n")
        return

    with open("borrow.dat", "rb") as f:
        print("\n--- Borrowed Books ---")
        while True:
            try:
                rec = pickle.load(f)
                print(f"Book: {rec['title']} (No: {rec['booknumber']})")
                print(f"Borrowed by: {rec['username']} (Phone: {rec['phoneno']})\n")
            except EOFError:
                break   

# ---------- MENU LOOP ----------
while True:
    print("======= Library Menu =======")
    print("1. Add New Book")
    print("2. Display All Books")
    print("3. Search Book by Number")
    print("4. Delete Book by Title")
    print("5. add user")
    print("6. display user")
    print("7. search user")
    print("8. delete user")
    print("9. Borrow Book")
    print("10. Display Borrowed Books")
    print("11. Exit")
    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid input! Please enter a number.\n")
        continue

    if choice == 1:
        add_newbook()
    elif choice == 2:
        display_book()
    elif choice == 3:
        r = int(input('Enter book number to search: '))
        search_book(r)
    elif choice == 4:
        r = input('Enter book title to delete: ')
        deleteRec(r)
    elif choice == 5:
        add_user()
    elif choice == 6:
        display_user()
    elif choice==7:
        s=input("enter the user  phone number to be to be searched")
    elif choice==8:
        r = input("Enter user name to delete: ")
        delete(r)
    elif choice == 9:
        borrow_book()
    elif choice == 10:
        display_borrowed_books()
    elif choice == 11:
        print("Exiting program. Goodbye!")
        break
    else:
        print("Invalid choice! Please try again.\n")
   
        
    
