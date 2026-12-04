# user predicts a number in between 1 to 9 so as to get a treasure
#initialize

treasure_code = 7
counter=3

while counter >= 0:

    guess_code=int(input("Enter a guess number between 1 and 9 inclusively: "))

    if guess_code == treasure_code :
        print("Well guessed You won a Treasure")
        break
    else:
        print(f"Try your chance again>>> Remain with {counter} trials")
    counter-=1

    print(" ")
print("Exiting! Thank you until next time")