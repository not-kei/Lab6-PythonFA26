#Olivia Dodds
#Python FA2026
#Due: December 10
#Lab 6: NumberCount
#Program asks user for starting, ending, and step values, then outputs those values. Then asks user if they want to play again

def numberCount():
    playAgain = "yes"

    while playAgain == "yes":
        #asks user for starting, ending, and step values
        start = int(input("Enter a starting value: "))
        end = int(input("Enter an ending value: "))
        step = int(input("Enter a step value: "))

        #outputs the values from start to end with the given step value
        while start <= end:
            print(start)
            start += step
    
        #asks user if they want to play again
        playAgain = input("Do you want to play again? (yes/no): ")
        if playAgain.lower() != "yes":
            print("Thanks for playing!")
            break

numberCount()