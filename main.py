from functions import displayInstructions, displayPoint, getMove, playAgain

"""
10,000
A dice game that can be played with 2 or more players
Made by Quentin Jackson
12/2/2026
"""

def main():
    print("\n")
    displayInstructions()
    replay = True
    
    while replay:
        gameOver = False 
        print("\n")


        numPlayers = input("How many players are there?: ")
        while not numPlayers.isdigit() or int(numPlayers) < 2:
            numPlayers = input("Invalid input, How many players are there?: ")
        points = [0] * int(numPlayers)
        

        displayPoint(input("Do you wish to see point values? y or n: ").lower())
        

        highScore = input("What is the score you want to play to? The higher the number the longer the game: ")
        while not highScore.isdigit() or int(highScore) <= 0:
            highScore = input("Invalid input, what is the score you want to play to?: ")
        highScore = int(highScore)


        playerNum = 0
        while not(gameOver):
            
            while playerNum < int(numPlayers) and not gameOver:
                points[playerNum] = getMove(playerNum, highScore, points[playerNum])

                if points[playerNum] >= highScore:
                    gameOver = True
                    print(f"\n 🎉 PLAYER {playerNum + 1} WINS 🎉 \n")
                
                playerNum += 1
            
            playerNum = 0

        replay = playAgain()


main()
