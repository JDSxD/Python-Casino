def Slot(money):
    # Imports
    import random
    import time
    import os

    os.system('cls' if os.name == 'nt' else 'clear')
    # Game loop
    while money > 0:
        # Show ascii "art"
        print("""
        Python Slots
********************************
*       1. Play                *
*       2. exit                *
********************************""")
        # Ask for user input 
        escolhaSlots = input("Escolha: ")
        os.system('cls' if os.name == 'nt' else 'clear')
        # Match user input
        match escolhaSlots:
            case "1":
                # Show ascii "art"
                print(f"********************************")
                print(f"*        Python Slots 🎰       *")
                print(f"*   Symbols: 🍓, 🍉, 🔔, 7️⃣     *")
                print(f"*   Current: {money} $             *")
                print(f"********************************")
                # Possible simbols
                symbols = ["🍓", "🍉", "🔔", "7️⃣"]
                # Ask the user for a bet amount
                bet = input("Enter your bet: ")
                os.system('cls' if os.name == 'nt' else 'clear')

                # Check if the bet isn't a digit
                if not bet.isdigit():
                    # If it isn't, show a message and ask again
                    print("Your bet must be a digit!")
                    time.sleep(1)
                    os.system('cls' if os.name == 'nt' else 'clear')
                    continue

                # Turns the bet into a number
                bet = int(bet)

                # Check if the bet is greather than the money
                if bet > money:
                    # If it is, show a message and ask again
                    print("Insuficient founds")
                    time.sleep(1)
                    os.system('cls' if os.name == 'nt' else 'clear')
                    continue

                # Checks if the bet is greather or equal to 0
                if bet <= 0:
                    # If it is, show a message and ask again
                    print("Bet must be greater than zero.")
                    time.sleep(1)
                    os.system('cls' if os.name == 'nt' else 'clear')  
                    continue

                # Take the bet ammount from users money                  
                money -= bet

                # Get random symbols
                s1, s2, s3 = random.choice(symbols), random.choice(symbols), random.choice(symbols)

                # Show a massage that it's spinning the wheel
                print("Spining the wheel...")
                time.sleep(1)
                os.system('cls' if os.name == 'nt' else 'clear')

                # Show the symbols
                print(f"****************************")
                print(f"|  {s1}  |  {s2}  |  {s3}  |")
                print(f"****************************")

                # Checks if the user winned or losed
                if s1 == "🍓" and s2 == "🍓" and s3 == "🍓":
                    # add the bet multiplied by 2 to user's money and shows message
                    money += bet*2
                    print("Jackpot, bet multiplyed by 2 was added to your money 🟢")
                elif s1 == "🍉" and s2 == "🍉" and s3 == "🍉":
                    money += bet*5 
                    # add the bet multiplied by 5 to user's money and shows message 
                    print("Jackpot, bet multiplyed by 5 was added to your money 🟢")
                elif s1 == "🔔" and s2 == "🔔" and s3 == "🔔":
                    money += bet*10
                    # add the bet multiplied by 10 to user's money and shows message
                    print("Jackpot, bet multiplyed by 10 was added to your money 🟢")                                    
                elif s1 == "7️⃣" and s2 == "7️⃣" and s3 == "7️⃣":
                    money += bet*20
                    # add the bet multiplied by 20 to user's money and shows message
                    print("Jackpot, bet multiplyed by 20 was added to your money 🟢")
                else:
                    # Else shows a lose message
                    print("You lose! 🔴") 
                time.sleep(2)  
                os.system('cls' if os.name == 'nt' else 'clear')

            case "2":
                # Exit the program
                break
