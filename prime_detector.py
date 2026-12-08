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

is_prime()

# redo
while True:
    recon = input("Check another number? (y/n): " ).lower()
    if recon == "y":
        is_prime()
    elif recon == "n":
        print("Done.")
        break
    else:  
        print("Invalid input. Enter 'y' or 'n'.")
