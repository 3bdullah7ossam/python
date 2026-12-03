from random import randint
import datetime
import math

list_info = []

FILE_PATH = r"/media/abdullah/second/python/Student_file.txt"


def get_value():
    
    while True:
        
        title = input("Enter the class title:\n").strip()
        
        if not title:
            
            print("Title cannot be empty. Try again.")
            
            continue
        
        if len(title) > 80:
            
            print("Title is too long (max 80 characters).")
            
            continue
        
        if title.isdigit():
            
            print("Title cannot be numbers only.")
            
            continue

        exists = any(
            
            item.get("Title", "").strip().lower() == title.lower()
            
            for item in list_info
            
        )
        
        if exists:
            
            choice = input("This title already exists. Add anyway? (yes / no): ").strip().lower()
            
            if choice != "yes":
                
                continue
            
        break

    while True:
        
        category = input("Enter the class category:\n").strip()
        
        if not category:
            
            print("Category cannot be empty. Try again.")
            
            continue
        
        if len(category) > 40:
            
            print("Category is too long (max 40 characters).")
            
            continue
        
        if category.isdigit():
            
            print("Category cannot be numbers only.")
            
            continue

        category = category.title()
        
        break

    while True:
        
        raw_ammount = input("Enter the class ammount:\n").strip()
        
        if not raw_ammount:
            
            print("Ammount cannot be empty. Try again.")
            
            continue

        try:
            
            ammount = float(raw_ammount)
            
        except ValueError:
            
            print("Please enter a valid number (e.g. 50 or 25.5).")
            
            continue

        if not math.isfinite(ammount):
            
            print("Please enter a finite number.")
            
            continue

        if ammount <= 0:
            
            print("Ammount must be greater than zero.")
            
            continue

        if ammount.is_integer():
            
            ammount = int(ammount)
            
        break

    return title, category, ammount


def info(title, category, ammount):
    
    record = {
        
        "Title": title,
        
        "Category": category,
        
        "Ammount": ammount,
        
        "Date": datetime.datetime.now().strftime("%Y-%m-%d"),
        
        "History": datetime.datetime.now().strftime("%H:%M:%S"),
        
        "ID": randint(100000, 999999),
        
    }
    
    return record


def add_elements():
    
    while True:
        
        t, c, a = get_value()
        
        rec = info(t, c, a)
        
        list_info.append(rec)

        add_more = input("Do you want to add more data? (yes / no):\n").strip().lower()
        
        if add_more != "yes":
            
            break


def show_records():
    
    if not list_info:
        
        print("No records in memory yet.")
        
        return

    print("\n--- Current Records ---")
    
    for item in list_info:
        
        print(item)


def delete_by_id():
    
    try:
        
        target_id = int(input("Enter 6-digit ID to delete: ").strip())
        
    except ValueError:
        
        print("Invalid ID. Please enter numbers only.")
        
        return

    new_list = []
    
    found = False

    for item in list_info:
        
        try:
            
            if item["ID"] == target_id:
                
                found = True
                
            else:
                
                new_list.append(item)
                
        except KeyError:
            
            new_list.append(item)

    if found:
        
        list_info[:] = new_list
        
        print(f"Record with ID {target_id} deleted.")
        
    else:
        
        print(f"No record found with ID {target_id}.")


def net_spent():
    
    target_date = input("Enter date (YYYY-MM-DD): ").strip()
    
    total_spent = 0

    for item in list_info:
        
        try:
            
            if item["Date"] == target_date:
                
                total_spent += item["Ammount"]
                
        except KeyError:
            
            continue

    print(f"Total spent on {target_date}: {total_spent}")


def save_to_file():
    
    if not list_info:
        
        print("No records to save.")
        
        return

    file = open(FILE_PATH, "a")
    
    for item in list_info:
        
        file.write(f"{item}\n\n")
        
    file.close()
    
    print("Records saved to file successfully.")


def main_menu():
    
    while True:
        
        print("\n=== Dorm & Study Ledger Menu ===")
        print("1. Show records")
        print("2. Add element")
        print("3. Delete by ID")
        print("4. Net spent on a date")
        print("5. Save to file")
        print("6. Exit")

        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            
            show_records()
            
        elif choice == "2":
            
            add_elements()
            
        elif choice == "3":
            
            delete_by_id()
            
        elif choice == "4":
            
            net_spent()
            
        elif choice == "5":
            
            save_to_file()
            
        elif choice == "6":
            
            print("Exiting program.")
            
            break
        
        else:
            
            print("Invalid choice. Please enter a number from 1 to 6.")



main_menu()







        
        
        
        



