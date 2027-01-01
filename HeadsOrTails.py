def HeadsOrTails(money):
    # imports
    import random
    import time
    import os

    # this cleans the terminal
    os.system('cls' if os.name == 'nt' else 'clear')

    # While true
    while money > 0:
        # Prints players money
        print("****** Python CoinFlip ******")
        print(f"Current: {money}$")

        # ask for user input
        bet = input("Enter your bet (Q to exit!): ").lower()
        os.system('cls' if os.name == 'nt' else 'clear')

        # Input cases:

        # Exit if user wants to quit
        if bet == "q":
            break
        
        # Checks if the 'bet' is not a digit
        if not bet.isdigit():
            print("Bet must be a digit!")
            time.sleep(1)
            os.system('cls' if os.name == 'nt' else 'clear')
            continue

        # If 'bet' is a digit convert it into a number
        bet = int(bet)

        # Checks if the user bet is greather than his money
        if bet > money:
            print("Insuficient founds.")
            time.sleep(1)
            os.system('cls' if os.name == 'nt' else 'clear')
            continue

        # Checks if the bet is greather than 0
        if bet <= 0:
            print("Bet must be Greater than zero!")
            time.sleep(1)
            os.system('cls' if os.name == 'nt' else 'clear')
            continue

        # Take the users bet minus his money from his money
        money -= bet

        # Ask for user input
        escolhaTails = input("Heads(H) or Tails(T)?: ").lower()

        # Matchs the user input
        match escolhaTails:
            case "heads" | "h":
                escolhaUser = "h"
            case "tails" | "t":
                escolhaUser = "t"
            case _:
                print("Escolha invalida!")
                continue

        # Fliping the coin animation
        os.system('cls' if os.name == 'nt' else 'clear')
        print("Fliping the coin")
        time.sleep(1)
        os.system('cls' if os.name == 'nt' else 'clear')
        print("Fliping the coin.")
        time.sleep(1)
        os.system('cls' if os.name == 'nt' else 'clear')  
        print("Fliping the coin..")
        time.sleep(1)
        os.system('cls' if os.name == 'nt' else 'clear')  
        print("Fliping the coin...")

        time.sleep(1)
        os.system('cls' if os.name == 'nt' else 'clear')        
        
        # Get random choice (Head or Tail)
        EscolhaAleatoria = random.choice(["h", "t"])

        # Checks if the user wins or not
        if EscolhaAleatoria == escolhaUser:
            print("You win! 🟢")
            print(f"{bet*2}$ was added to your acount.")
            money += bet*2
            time.sleep(2)
            os.system('cls' if os.name == 'nt' else 'clear') 
        else:
            print("You lose! 🔴")
            print(f"-{bet}")
            time.sleep(2)
            os.system('cls' if os.name == 'nt' else 'clear') 

# Runs the program
if __name__ == "__main__":
    HeadsOrTails(100)