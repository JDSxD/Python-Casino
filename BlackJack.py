def BlackJack(money):
    # Imports
    import os
    import time
    import random

    # GAME LOGIC?RULES
    # Perguntar a aposta:
    # Ifs depois de perguntar
    # vai dar duas cartas para o dealer e duas para o player e mostrar os valores
    # O player pode dar "Hit" ou "Stand"
    # Se ele der stand Ele fica com as mesmas cartas e deixa o Dealer jogar
    # Se ele der hit ele ganha uma carta e pode jogar denovo o "Hit" ou o "Stand" 

    cartas = {
        "Copas": {
            "A": 11,
            "2": 2,
            "3": 3,
            "4": 4,
            "5": 5,
            "6": 6,
            "7": 7,
            "8": 8,
            "9": 9,
            "10": 10,
            "J": 10,
            "Q": 10,
            "K": 10
        },
        "Ouros": {
            "A": 11,
            "2": 2,
            "3": 3,
            "4": 4,
            "5": 5,
            "6": 6,
            "7": 7,
            "8": 8,
            "9": 9,
            "10": 10,
            "J": 10,
            "Q": 10,
            "K": 10
        },
        "Paus": {
            "A": 11,
            "2": 2,
            "3": 3,
            "4": 4,
            "5": 5,
            "6": 6,
            "7": 7,
            "8": 8,
            "9": 9,
            "10": 10,
            "J": 10,
            "Q": 10,
            "K": 10
        },
        "Espadas": {
            "A": 11,
            "2": 2,
            "3": 3,
            "4": 4,
            "5": 5,
            "6": 6,
            "7": 7,
            "8": 8,
            "9": 9,
            "10": 10,
            "J": 10,
            "Q": 10,
            "K": 10
        }
    }

    baralho = []

    # Send the cards values to 'baralho'
    for naipe, valores in cartas.items():
        for carta, valor in valores.items():
            baralho.append((carta, valor, naipe))

    # Set the dealer and the player cards total to 0
    valorPlayer = 0
    valorDealer = 0

    # Game loop
    while money > 0:
        # This cleans the terminal:
        os.system('cls' if os.name == 'nt' else 'clear')

        # Shows user money
        print("***** Python BlackJack *****")
        print(f"Current: {money}$")

        # Ask for user input
        bet = input("Enter Your bet (Q to quit): ").lower()

        # Quits if the player chose to quit
        if bet == "q":
            break
        os.system('cls' if os.name == 'nt' else 'clear')

        # Checks if user input isn't a digit
        if not bet.isdigit():
            print("Your bet must be a number!")
            time.sleep(1)
            os.system('cls' if os.name == 'nt' else 'clear')
            continue

        # convert the 'bet' into a intiger 
        bet = int(bet)

        # Checks if user bet is greather than his money
        if bet > money:
            print("Insuficient Founds")
            time.sleep(1)
            os.system('cls' if os.name == 'nt' else 'clear') 
            continue 

        # Checks if bet is greather than 0   
        if bet <= 0:
            print("Bet must be greater than zero")
            time.sleep(1)
            os.system('cls' if os.name == 'nt' else 'clear')
            continue

        # Takes users money minus users bet
        money -= bet

        # Começa os jogos!

        # Give dealer 3 cards value
        valorDealer += random.choice(baralho)[1]
        valorPlayer += random.choice(baralho)[1]
        valorPlayer += random.choice(baralho)[1]

        # Show values
        print(f"Dealer: {valorDealer}+?")
        print(f"---------------")
        print(f"You: {valorPlayer}")
        
        # Checks if player value is greather than 0 (This was a bug fix)
        if valorPlayer > 21:
            print("You Lose! 🔴")
            time.sleep(1) 

        # Game Loop 
        while True:
            # Ask for user input
            EscolhaUser = input("Hit(H) or Stand(S): ").lower()
            os.system('cls' if os.name == 'nt' else 'clear')

            # Matches user input
            match EscolhaUser:
                case "hit" | "h":
                    # If he hits give him one more card
                    valorPlayer += random.choice(baralho)[1]

                    # Show values
                    print(f"Dealer:{valorDealer}")
                    print(f"---------------")
                    print(f"You:{valorPlayer}")  

                    # Wait two seconds                  
                    time.sleep(2)

                    # Checks if user value is greather than 21
                    if valorPlayer > 21:
                        # If it is shows that he lost
                        os.system('cls' if os.name == 'nt' else 'clear')
                        print("You Lose! 🔴")
                        time.sleep(1)  
                        # Reset the values
                        valorDealer = 0
                        valorPlayer = 0  
                        os.system('cls' if os.name == 'nt' else 'clear')                      
                        break 

                    # Checks if players value is equal to 21
                    if valorPlayer == 21:
                        # If it is shows that he win
                        os.system('cls' if os.name == 'nt' else 'clear')
                        print("You win! 🟢")
                        print(f"{bet*2}$ was added to your acount!")
                        time.sleep(1)
                        os.system('cls' if os.name == 'nt' else 'clear')

                        # Give him the prize
                        money += bet*2 

                        # Reset the values
                        valorDealer = 0
                        valorPlayer = 0                        
                        break                  
                    continue  

                case "stand" | "s":
                    # Give the dealer one card
                    valorDealer += random.choice(baralho)[1]
                    # Show values
                    print(f"Dealer: {valorDealer}")
                    print(f"---------------")
                    print(f"You: {valorPlayer}")
                    time.sleep(2)

                    # Dealer loop/Dealer logic
                    while valorPlayer > valorDealer:
                        # Checks if players value is greather than dealers value
                        if valorPlayer > valorDealer: 
                            # If it is add a card for him                        
                            valorDealer += random.choice(baralho)[1]
                            os.system('cls' if os.name == 'nt' else 'clear')
                            # Show values
                            print(f"Dealer:{valorDealer}")
                            print(f"---------------")
                            print(f"You:{valorPlayer}")
                            time.sleep(2)
                            os.system('cls' if os.name == 'nt' else 'clear')    
                            # Stops if he lost           
                            if valorDealer > 21:
                                break
                            # Checks if dealer's value is equal to 21 
                            if valorDealer == 21:
                                break

                    # Checks if dealer's value is greather than the player value
                    if valorDealer > valorPlayer:
                        # If dealer value is greather than 21 the player wins
                        if valorDealer > 21:
                            os.system('cls' if os.name == 'nt' else 'clear')
                            # Show the message and the earnins
                            print("You win! 🟢")
                            print(f"{bet*2}$ was added to your acount!")
                            time.sleep(1)
                            os.system('cls' if os.name == 'nt' else 'clear')
                            # Add the winned value to the players money
                            money += bet*2  
                            # Reset the values
                            valorDealer = 0
                            valorPlayer = 0 
                            # Stops                           
                            break 
                        # Else, he lost   
                        else:                  
                            os.system('cls' if os.name == 'nt' else 'clear')
                            # Show message
                            print("You lose 🔴")
                            time.sleep(1)
                            os.system('cls' if os.name == 'nt' else 'clear')
                            # Reset the values
                            valorDealer = 0
                            valorPlayer = 0 
                            # Stops                           
                            break

                    # Checks if dealers value is equals to player value
                    if valorDealer == valorPlayer:
                        # If it is, it's a tie
                        os.system('cls' if os.name == 'nt' else 'clear')
                        print("Tie ⁉️")
                        time.sleep(1)
                        os.system('cls' if os.name == 'nt' else 'clear')  
                        # Reset the value
                        valorDealer = 0
                        valorPlayer = 0    
                        # Stops                    
                        break   
                    # If it isn't              
                    else:
                        # Show the message and the earnins
                        os.system('cls' if os.name == 'nt' else 'clear')
                        print("You win! 🟢")
                        print(f"{bet*2}$ was added to your acount!")
                        time.sleep(1)
                        os.system('cls' if os.name == 'nt' else 'clear')
                        # Add the winned value to the players money
                        money += bet*2
                        # Reset values
                        valorDealer = 0
                        valorPlayer = 0
                        # Stops  
                        break

# Runs the code
if __name__ == "__main__":
    BlackJack(100)