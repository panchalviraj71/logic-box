while True:
    print("Welcome to Pattern Generator and number analyzer")
    print("select an option")
    print("1. Right-Anlged Triangle")
    print("2. Pyramid")
    print("3. left-Angled Triangle")
    print("4. AnaLyze a range of number")
    print("5. Exit")
    choice = int(input("Enter your choice: "))
    if choice <=0:
        print("Invalid choice. Please select a valid option.")
        continue
    elif choice == 1:
        print("you choose 1")
        row = int(input("Enter the number of rows: "))
        for i in range(1, row + 1):
            for j in range(1, i + 1):
                print("*", end=" ")
            print()
        
    elif choice == 2:
        print("you choose 2")
        row = int(input("Enter the number of rows: "))
        for i in range(row):
            for space in range(row - i - 1):
                print(" ", end="")
            for j in range(2 * i + 1):
                print("*", end=" ")
            print()
            
    elif choice == 3:
        print("you choose 3")
        row = int(input("Enter the number of rows: "))
        for i in range(1, row + 1):
            for j in range(1, i + 1):
                print("*", end=" ")
            print()
           
    elif choice == 4:
        start = int(input("Enter the start of the range: "))
        end = int(input("Enter the end of the range: "))
        
        if end < start:
            print("Invalid range. The end value must be greater than or equal to the start value.")
            continue
        total_sum = 0
        for i in range(start, end + 1):
            if i == 0:
                pass
            elif i % 2 == 0:
                print(f"{i} is even")
            else:
                print(f"{i} is odd")
            total_sum += i
        print(f"The sum of numbers from {start} to {end} is: {total_sum}")

    elif choice == 5:
        print("Thank you.")
        break
    
    else:
        print("Invalid choice. Please select a valid option.")