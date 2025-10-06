# To print sum of n natural numbers
""" sum = 0
for n in range(1,8):
    sum += n
print("sum of natural number upto", n, "is", sum) """


# Guess the number game
""" import random 
number = random.randint(10,50)
life = 5
while(life!=0):
    guess = int(input("Guess a no. between 10-50: "))
    if(number == guess):
        print("You guessed right!")
        break
    else: 
        life -= 1
        print("Worng guess! Try agian")
        print("Life left:", life)

if(life==0):
    print("You lost!") """