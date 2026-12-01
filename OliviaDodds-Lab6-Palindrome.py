#Olivia Dodds
#Python FA2026
#Due: December 10
#Lab 6: Palindrome
#Program asks user for a string, then checks if the string is a palindrome. Then asks user if they want to play again

#checks if the given string is a palindrome
def isPalindrome(word):
    #removes spaces and converts the string to lowercase
    word = word.replace(" ", "").lower()
    index = 0
    lastIndex = len(word) - 1

    #checks if the string is a palindrome by comparing the first and last characters, then moving inward
    while index < lastIndex:
        if word[index] != word[lastIndex]:
                return False
                
        index += 1
        lastIndex -= 1
    return True


#controls the program, running the isPalindrome function and asking the user if they want to play again
def main():
     playAgain = "yes"

    #while playAgain is yes, the program will ask the user for a string and check if it is a palindrome
     while playAgain == "yes":
        word = input("Enter a string to check if it is a palindrome: ")

        #checks if the string is a palindrome and outputs the result
        if isPalindrome(word):
            print(word, "is a palindrome.")
        else:
            print(word, "is not a palindrome.")

        #asks user if they want to play again
        playAgain = input("Do you want to play again? (yes/no): ")
        
        #if player says no, break from the loop and end the program
        if playAgain.lower() != "yes":
            print("Thanks for playing!")
            break

main()