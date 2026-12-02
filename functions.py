from random import randint

def randomRolls(numDice):
    """
    paramaters:

        numDice - an integer that tells the function how many dice it needs to generate

    returns: 

        rolls - the array of dice rolls

    Generates random numbers from 1 - 6 to simulate dice rolls depending on how many dice it is given using numDice
    """
    rolls = [0] * numDice 
    for i in range(numDice):
        roll = randint(1, 6)
        rolls[i] = roll
    rolls = sorted(rolls)
    print(rolls)
    return rolls

def displayInstructions():
    """
    Displays the instructions for the game
    """

    print("The game is called 10,000, a simple dice game where you roll dice aiming for 1's, 5's, and by getting 3 or more of a kind or specific combos for bonus points. ")
    print("Each turn the player will roll dice and choose to keep one or more if they are viable options for points. ")
    print("The player's or computer's turn ends when they get a roll that results in no points being rewarded. The player may choose to stop rolling at any time to permanently cash in their points. ")
    print("The first person to reach the desired point score wins, good luck and have fun!")

def displayPoint(reply):
    """
    Displays the point scores depending on the users input stored in the "reply" parameter
    """

    if reply == "y":
        print("\n5's = 50 points. \n\n1's = 100 points. \n\nDOO DADS (getting three pairs in one roll, example: 1,1  3,3  5,5) = 1500 points. ")
        print("\nStraight = 2500 points. \n\nThree of a kind = 100x the number of the dice (example: 3, 3, 3 = 300 points, except 1's which give 1000) \n")
        print("Four or five of a kind work the same as three except each added die multiplies the result by 2 (example: 4, 4, 4, 4 = 800 points.) \n")
        print("Shooting the moon is when all six dice are the same on a single roll, this results in an instant win for the player. \n")

def getMove(playerNum, desired, points):
    """
    paramaters:

        playerNum - which players turn it is 
        desired - the number that needs to be reached for the player to win 
        points - the permanant points the player has scored before this turn

    returns:

        points + turnPoints - the players previous points with the points made this turn added

    
    This is the Turn system for the entire game, it displays which users turn it is, 
    thier total points, and then repeats until the users turn ends by either rolling a 0 for a round or
    by choosing to keep the current points score at the time. 
    
    """

    playable = True
    print("\n")
    print(f"Player {playerNum + 1}'s turn, roll result: ")
    print(f"Player {playerNum + 1}'s total points: {points}")

    numRolls = 6        
    turnPoints = 0      
    
    while playable:
        rolls = randomRolls(numRolls)  
        rollPoints, numRolls = scorePoint(rolls, desired)
        
        if rollPoints <= 0:
            print("Turn over. You scored 0 points on this roll.")
            turnPoints = 0
            playable = False
        else:
            turnPoints += rollPoints
            print(f"You have {numRolls} dice left. Total turn score: {turnPoints}")
            
            if numRolls == 0:
                print("Hot dice! Resetting back to 6 dice.")
                numRolls = 6  
                
            answer = input("Continue rolling? y or n: ").lower()
            while not (answer == "y" or answer == "n"):
                answer = input("Invalid input, Continue rolling? y or n: ").lower()
                
            if answer == "n":
                playable = False

    return points + turnPoints

def scorePoint(rolls, desired):

    """
    parameters: 

        rolls - the array containing the dice
        desired - the number that needs to be reached for the player to win 

    returns:

        points - the points the user got this roll depending on what the dice were
        numDice - the number of dice remaining depending on which dice were kept from being scored


    This is the points scoring system for the game, it detects if a roll results in a combo 
    or if any of the dice can be kept to keep score and returns the points accordingly 
    while decreasing the number of dice that remain.
    If there are multiple dice that can be kept, it asks the user which they wish to keep.
    """
    points = 0
    numDice = len(rolls)
    stop = False

    num1s = rolls.count(1)
    num2s = rolls.count(2)
    num3s = rolls.count(3)
    num4s = rolls.count(4)
    num5s = rolls.count(5)
    num6s = rolls.count(6)

    doubles = sum(1 for count in [num1s, num2s, num3s, num4s, num5s, num6s] if count == 2)
    if doubles == 3:
        print("DOO DADS!")
        points = 1500
        numDice = 0
        stop = True

    if not stop and 6 in [num1s, num2s, num3s, num4s, num5s, num6s]:
        print(" 🎉 YOU SHOT THE MOON 🎉")
        points = desired
        numDice = 0
        stop = True

    if not stop and num1s == 1 and num2s == 1 and num3s == 1 and num4s == 1 and num5s == 1 and num6s == 1:
        print("You got a straight!")
        points = 2500
        numDice = 0
        stop = True

    if not stop:
        counts = {2: num2s, 3: num3s, 4: num4s, 6: num6s}
        for num, count in counts.items():
            if count == 5:
                points += num * 100 * 4
                numDice -= 5
            elif count == 4:
                points += num * 100 * 2
                numDice -= 4
            elif count == 3:
                points += num * 100
                numDice -= 3

        if num5s == 5:
            points += 2000
            numDice -= 5
            num5s = 0
        elif num5s == 4:
            points += 1000
            numDice -= 4
            num5s = 0
        elif num5s == 3:
            points += 500
            numDice -= 3
            num5s = 0

        if num1s == 5:
            points += 4000
            numDice -= 5
            num1s = 0
        elif num1s == 4:
            points += 2000
            numDice -= 4
            num1s = 0
        elif num1s == 3:
            points += 1000
            numDice -= 3
            num1s = 0

        if num5s > 0:
            
            user_input = input(f"You got {num5s} remaining 5's, how many would you like to keep? ")
            while not user_input.isdigit() or int(user_input) < 0 or int(user_input) > num5s:
                user_input = input(f"Invalid choice. Please enter a number from 0 to {num5s}: ")
                
            keep_fives = int(user_input)
            points += keep_fives * 50
            numDice -= keep_fives


        if num1s > 0:
           
            user_input = input(f"You got {num1s} remaining 1's, how many would you like to keep? ")
            while not user_input.isdigit() or int(user_input) < 0 or int(user_input) > num1s:
                user_input = input(f"Invalid choice. Please enter a number from 0 to {num1s}: ")
                
            keep_ones = int(user_input)
            points += keep_ones * 100
            numDice -= keep_ones


    if points > 0:
        print(f"This roll scored: {points} points")
    else:
        print("Sorry, you got no points")

    return points, numDice

def playAgain():
    """
    returns:

        a boolean depending on the users choices

    
    Asks the user if they wish to play again and returns a True if yes, and a False if no
    
    """
    answer = input("Would you like to play again? y or n: ").lower()
    
    while answer != "y" and answer != "n":
        answer = input("Invalid input, Would you like to play again? y or n: ").lower()
        
    if answer == "y":
        reply = True
    else:
        reply = False

    return reply
