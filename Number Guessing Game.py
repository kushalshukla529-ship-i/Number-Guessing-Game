import random   # computer chooses a random value

num = random.randint(1, 2)   # randint() gives a random number between 1 and 2

for i in range(100):   # loop can run up to 100 times
    user = int(input("Enter the number 😮‍💨: "))

    if num == user:
        print("Correct, you won!!")
        break
    else:
        print("Try again!!")