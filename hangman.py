'''
Name: Rayyan Patel
TA: Christopher Kolios and Alec De Sousa
Course Code: CPS109 - 112 - LAB

This program takes the famous game hangman and implements it in python with a
few differences. First of all the program implements classic hangman were the
user trys to guess a word by guessing a letter or the word its self. The user
will get a certain amount of lives. Each incorrect guess for a letter or word
results in one life lost.When the user runs out of lives, are guesses the word 
the program ends.The first one is the user will be able to pick a difficuilty 
level between easy, medium, and hard. Depending on the difficuilty level the 
user will get a certain amount of hints and lives.

The program will start by asking the uer if they would like to play or quit.
If the user decides to quit the program ends. If the user decides to play, the
program asks the user if they would like play easy, medium, or hard mode. The
differences between each mode is just the number of lives and hints the user
gets. After that the program calls the function get_random_word() to get the 
random word from a list of 530 words. The get_main_word() function imports 
random,opens up the file, chooses a random number from 1 to 530, and then reads 
that many lines, and stores that word into a variable.Then the program calls the 
function called play() which runs the main logic for the hangman game. It
starts by defining all the variables needed, printing everything necessary to
the hangman game which includes hangman stages, underscores representing the 
random word, and more. Then the function gets a user input depending on the
length and if the guess is alphabetic differentings happen. If the guess is a 
singular letter then program checks if the guess was alredy guessed if so a 
message gets printed, if the guess was not alredy guessed it checks if the
guess is in the random word and if so then variables like guessed_letter get 
updated, a message gets printed to the user, and the underscores representing 
the random word gets updated. If the letter that was guessed is not in the 
random word then a messaage gets printed. Now if the guess was alphabetic and 
its length was greater then two the same steps happen for if the guess was a 
singular letter. If the guess was a number, symbols, or something that is not
valid then the program tells the user to enter a valid guess. After that the
program starts printing everything necessary to the hangman game which includes 
hangman stages, underscores representing the random word, and more. After that
the program goes over the logic for the hints. The program checks if the a hint
was alredy used and the difficuilty level. Depending on that the program runs 
the logic for the hints. It starts by asking if the user wants a hint and
handles if any invalid input was entered. If the user does not wnat an hint 
then the program just goes back to the top and askes the user for a guess. If
the user wants a hint then the program ouputs a letter that is in the random
word and goes back to the top and askes the user for a guess. All of this
continues to happend until the user runs out of lives or guessed the word.
After that the program restarts from the beginning where it asks if the wants
to play or quit.
'''

#Makes a function to get a random word from the text file.
def get_random_word():
    import random

    #The try and except block makes sure that if getting a random word causes an error then it handles it.
    try:
        #The Next two lines opens the file and pick a random number between 0 and 530.
        file = open("words.txt", "r")
        random_word = random.randint(1, 530)
        
        #The for loop reads the number of lines depending on the number generated above.
        for i in range(random_word - 1):
            file.readline()
        
        #The next three lines gets the random word, makes sure no new line character is in the word, and closes the file.
        random_word = file.readline()
        random_word = random_word.replace("\n", "")
        file.close()
        
        return random_word
    
    #The except block stops the program if the file containing all the word is not found.
    except FileNotFoundError:
        quit()

#Makes a function which hold the main logic of the game and game play
def play(chosen_word, difficuilty_level):
    #Creates the hagman stages in a list.
    hangman_stages = [
#head, torso, two arms, two legs:
'''
- - - - - -
|         |
|         O
|        \|/
|         |
|        / \\
-
''',

#head, torso, two arms, one leg:
'''
- - - - - -
|         |
|         O
|        \|/
|         |
|        /
-
''',

#head, torso, two arms:
'''
- - - - - -
|         |
|         O
|        \|/
|         |
|
-
''',

#head, torso, one arm:
'''
- - - - - -
|         |
|         O
|        \|
|         |
|
-
''',

#head, torso
'''
- - - - - -
|         |
|         O
|         |
|         |
|
-
''',

#head
'''
- - - - - -
|         |
|         O
|
|
|
-
''',

#starting stage. Empty:
'''
- - - - - -
|         |
|
|
|
|
-
''']

    # The next seven lines of code sets/resets all the main variables used.
    guess = ""
    word_completion = " _" * len(chosen_word)
    word_completion_list = []
    guessed_letter = []
    guessed_word = []
    chosen_word_list = list(chosen_word)
    hint_used = False
    
    #The if/elif/else block sets the lives/hints_used depending on what the user chose as the difficuilty level.
    if (difficuilty_level == 1):
        lives = 6
    
    elif (difficuilty_level == 2):
        lives = 4
        
    else:
        lives = 2
        hint_used = True
    
    #The next four lines of code prints lets play hangman, the current hangman stage, the underscores representing the word, and the number of tries left.
    print("\nLet's Play Hangman!")
    print(hangman_stages[lives])
    print(word_completion)
    print(f"\nTries Left {lives}:")
    
    #The while loop runs the main logic and it runs until the lives is greater then 0 and the word is guessed.
    while ("_" in word_completion and lives > 0):
        #The next two line gets the input from the user and makes it lowercase.
        guess = input("\nPlease enter a letter or word: ")
        guess = guess.lower()
        
        #The if/elif/else block checks if a single letter was entered, if a word was entered, and if the guess was a letter or something else. 
        if (len(guess) == 1 and guess.isalpha()):
            
            #The if blcok checks if the guess was already guessed and if so then it tells the user.
            if (guess in guessed_letter):
                print(f"\nYou have already guessed the letter {guess}.")
            
            #The elif block checks if the guess was not already guessed then it does a few things.
            elif (guess in chosen_word):
                #Adds the guess to the list containing the guessed letters.
                guessed_letter.append(guess)
                
                #The for loop removes the guess from a list containing all the letters of the random word.
                for i in range(len(chosen_word)):
                    if (guess in chosen_word_list):
                        chosen_word_list.remove(guess)
                
                #Tells the user their guess was in the random word chosen.
                print(f"\nGood job the letter {guess} is in the word.")
                
                #Turns the word_completion_list to a list. 
                word_completion_list = list(word_completion)
                
                #The for loop switches the _ for the guess.
                for i in range(len(chosen_word)):
                    #If the guessed letter is at a certain position replace the _ for the guess.
                    if (chosen_word[i] == guess):
                        #Removes the _.
                        word_completion_list.pop(i+i+1)
                        #Puts in the guess at the position.
                        word_completion_list.insert(i+i+1, guess)
                
                #Makes the word_completion_list into a string and stores it into word_completion.
                word_completion = "".join(word_completion_list)
                
            #The else block telles the user their guess is not in the word, adds the guess to the guessed_letter list, and subtracts one from the lives.
            else:
                print(f"\nSorry the letter {guess} is not in the word.")
                guessed_letter.append(guess)
                lives -= 1
            
        #If the guess length was greater then 2 and is alphabetic then does the following.
        elif (len(guess) >= 2 and guess.isalpha()):
            
            #The if blcok checks if the guess was already guessed and if so then it tells the user.
            if (guess in guessed_word):
                print(f"\nYou have already guessed the word {guess}.")
            
            #The elif block checks if the guess was not already guessed then it does a few things.
            elif (guess == chosen_word):
                #Sets the word_completion to empty.
                word_completion = ""
                #The for loop sets the word_completion to the random word with spaces in between.
                for i in range(len(chosen_word)):
                    word_completion += " " + chosen_word[i]
            
            #The else block telles the user their guess is not in the word, adds the guess to the guessed_word list, and subtracts one from the lives.
            else:
                print(f"\nSorry {guess} is not the word.")
                guessed_word.append(guess)
                lives -= 1
        
        #The else telles the user to enter a letter or word.
        else:
            print("\nPlease enter a letter or word: ")
        
        #The next four lines of code prints the current hangman stage, the underscores representing the word, the number of tries left, and the words alredy guessed.
        print(hangman_stages[lives])
        print(word_completion)
        print(f"\nTries Left {lives}:")
        print("\nLetters Guessed: ", end = "")
        
        #The for loop and print statement allows the letters guess to be on the same line
        for i in guessed_letter:
            print(i + " ", end = "")
        
        print()
        
        #The while loop runs the logic for the hints.
        while ((lives == 3 and "_" in word_completion and hint_used == False and difficuilty_level == 1) or (lives == 2 and "_" in word_completion and hint_used == False and difficuilty_level == 2)): 
            #The next three lines asks the user if they want a hint or not.
            print("\nWould you like a hint. THIS IS THE ONLY TIME YOU WILL GET OFFERED A HINT!:")
            print("\nEnter 1 for yes.")
            print("\nEnter 2 for no.")
            
            #Gets the input from the user and stroes it.
            choice = input("\nEnter your choice: ")
            
            #If the user wants a hint the print statement tells the user a letter in the word, removes that letter from the chosen_word_list, and sets hint_used to True.
            if (choice == "1"):
                print(f"\nThe letter {chosen_word_list[0]} is in the word.")
                chosen_word_list.pop(0)
                hint_used = True
            
            #If the user doesent want a hint the hint_used gets sets to True, and breaks thw while loop.
            elif (choice == "2"):
                hint_used = True
                break
            
            #If a invalid input was entered then runs the while loop again.
            else:
                pass
        
        #If lives equal 0 tell the user they lost and what the random word is.
        if (lives == 0):
            print(f"\nYou lost! The word was {chosen_word}. Good luck next time!")
        
        #If no _ are left in the word_completion then tell the uer they guessed the letter.
        if ("_" not in word_completion):
            print("\nGood job you guessed the word! You win!")
            
#Makes a function for the main menu allowing the user to play, and choose difficuilty level
def main_menu():
    #Prints a welcome message.
    print("\nWelcome to hangman simulator!")
    
    #Makes an infinite while loop which runs the logic for the program to run more then once if the user want to play again.
    while (True):
        #Asks the user if they want to play or quit.
        print("\nEnter 1 to play.")
        print("\nEnter 2 to quit.")
        
        #Gets the input and stores it into choice.
        choice = input("\nEnter your choice: ")
        
        #The if/elif/else block does different things depending on if the user want to play or quit.
        if (choice == "1"):
            #If the user wnat to play the program asks the user what difficuilty level they want.
            print("\nWhat difficuilty level do you wnat: ")
            
            #Makes and infinite while loop which gets and validates the input for difficuilty level. 
            while (True):
                print("\nEnter 1 for easy mode.")
                print("\nEnter 2 for medium mode.")
                print("\nEnter 3 for hard mode.")
                
                #The try and except block makes sure no errors causes the program to crash.
                try:
                    #Gets input from the user and stores it.
                    difficuilty = int(input("\nEnter your choice: "))
                    
                    #If a valid input was entered then is breakes the while loop.
                    if (difficuilty == 1 or difficuilty == 2 or difficuilty == 3):
                        break
                    
                    #If input is invalid then the program tells the user to enter a valid number.
                    else:
                        print("\nPlease enter a valid number.")
                    
                #The excepts catches the error if the input entered a string. 
                except ValueError:
                    print("\nPlease enter a number.")
            
            #This line calls the function to run the main logic for hangman.
            play(get_random_word(), difficuilty)
        
        #If the user enters two then the program tells the user thank you for playing and breaks the while loop.
        elif (choice == "2"):
            print("\nThank you for playing!")
            break
            
        #The else telles the user to entre a valid number.
        else:
            print("\nPlease enter a valid number.")

#Calls the main_menu() funciton to run the program
main_menu() 