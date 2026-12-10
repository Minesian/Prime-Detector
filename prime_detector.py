# Made by Minesian. Github: github.com/Minesian

# prime detector
def is_prime():

# legal ns
    try:
        n = int(input("Enter a positive integer: "))
    except ValueError:
        print("Invalid input. Enter a positive integer.")
        return

# conditions
    if n <= 0:
        print("Invalid number. Enter a positive integer.")
        return

    if n == 1:
        print(f"{n} is not prime.")
        return
    
    elif n == 2:
        print(f"{n} is prime.")
        return
    
    elif n % 2 == 0:
        print(f"{n} is not prime.")
        return

    for i in range(3, int(n ** 0.5) + 1, 2):
        if n % i == 0:
            print(f"{n} is not prime.")
            return
        
    else:
        print(f"{n} is prime.")

#redo
running = True

while running:

    is_prime()

    while True:
        again = input("Check another number? (y/n): ")
        if again == "y":
            break

        if again == "n":
            running = False
            print("Done.")
            break

        else:  
            print("Invalid input. Please enter 'y' or 'n'.")
