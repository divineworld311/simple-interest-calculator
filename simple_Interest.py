while True:
    print("\n----Simple Interest Calculator----")
    print("1. Calculate Simple Interst")
    print("2. Exit")
    
    Choice = input("Enter your choice: ")
    
    if Choice == '1':
        p = float(input("Enter principal: "))
        r = float(input("Enter rate: "))
        t = float(input("enter time: "))
        si = (p * r * t) / 100
        print("Simple Interest is: ", si)

    elif Choice == '2':
        print("Thank you for using the Simple Interest Calculator.")
        break 
    else:
        print("Invalid choice. Please try again.")     
        
