def RideTheBus(money):

    # Cards and their values
    cartas = {
        "copas": {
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
        "ouros": {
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
        "paus": {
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
        "espadas": {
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

    # Imports
    import random
    import time
    import os

    # Game loop
    while money > 0:
        # Reset bet multiplier
        betmulti = 0

        # Show user money
        print(f"Current: {money}")

        # Ask for user input
        bet = input("Enter your bet (Q para sair): ").lower()

        # Quits if the player chose to quit
        if bet == "q":
            print("bye")
            break

        # Cleans the terminal
        os.system('cls' if os.name == 'nt' else 'clear')

        # Checks if user input isn't a digit
        if not bet.isdigit():
            print("Bet must be a digit! ")
            continue

        # Convert bet into an integer
        bet = int(bet)

        # Checks if bet is greather than users money
        if bet > money:
            print("Insuficient founds! ")
            continue

        # Checks if bet is greather than 0
        if bet <= 0:
            print("Bet must be greather than 0! ")
            continue

        # Takes users money minus users bet
        money -= bet

        # Game starts!

        # Give the player a random card value
        carta01 = random.choice(baralho)[1]

        # Choose a random color
        RedOrBlack = random.choice(["red", "black"])

        # Ask for user input
        UserRedOrBlack = input(f"Red or Black? ('F' forfeit and collect ${bet}): ").lower()
        os.system('cls' if os.name == 'nt' else 'clear')

        # Checks if user input is valid
        while UserRedOrBlack not in ["red", "black", "f"]:
            UserRedOrBlack = input(f"Red or Black? ('F' forfeit and collect ${bet}): ").lower()
            os.system('cls' if os.name == 'nt' else 'clear')

        # If the player chooses to forfeit, return his bet
        if UserRedOrBlack == 'f':
            money += bet
            print("bye")
            time.sleep(2)
            os.system('cls' if os.name == 'nt' else 'clear')
            break

        # Checks if the player guessed the correct color
        if UserRedOrBlack == RedOrBlack:
            print("Você venceu essa!")
            print(f"Cor: {RedOrBlack}, sua escolha: {UserRedOrBlack}")

            # Add the reward to bet multiplier
            betmulti += bet * 2
            time.sleep(2)
            os.system('cls' if os.name == 'nt' else 'clear')

        # If he guessed the wrong color, he loses
        else:
            print("Você perdeu! ")
            print(f"Cor: {RedOrBlack}, sua escolha: {UserRedOrBlack}")
            time.sleep(2)
            os.system('cls' if os.name == 'nt' else 'clear')
            break

        # Show the previous card value
        print(f"Valor da carta anterior: {carta01}")

        # Give the player another random card value
        carta02 = random.choice(baralho)[1]

        # Ask if the next card will be higher or lower
        HigherOrlower = input(f"Higher or lower? ('F' forfeit and collect ${betmulti}): ").lower()
        os.system('cls' if os.name == 'nt' else 'clear')

        # Checks if user input is valid
        while HigherOrlower not in ["higher", "lower", "f"]:
            HigherOrlower = input(f"Higher or lower? ('F' forfeit and collect ${betmulti}): ").lower()
            os.system('cls' if os.name == 'nt' else 'clear')

        # If the player chooses to forfeit, collect his current reward
        if HigherOrlower == 'f':
            money += betmulti
            print("bye")
            time.sleep(2)
            os.system('cls' if os.name == 'nt' else 'clear')
            break

        # Checks the players choice
        match HigherOrlower:
            case "higher":
                # Checks if the second card is higher or equal to the first one
                if carta02 >= carta01:
                    print("Você venceu essa!")
                    print(f"A carta2: {carta02} é maior que {carta01}!")

                    # Add the reward to bet multiplier
                    betmulti += bet
                    time.sleep(2)
                    os.system('cls' if os.name == 'nt' else 'clear')

                # If the card isn't higher, the player loses
                else:
                    print("Você perdeu! ")
                    print(f"A carta2: {carta02} não é maior que {carta01}!")
                    time.sleep(2)
                    os.system('cls' if os.name == 'nt' else 'clear')
                    break

            case "lower":
                # Checks if the second card is lower or equal to the first one
                if carta02 <= carta01:
                    print("Você venceu essa!")
                    print(f"A carta2: {carta02} é menor que {carta01}!")

                    # Add the reward to bet multiplier
                    betmulti += bet
                    time.sleep(2)
                    os.system('cls' if os.name == 'nt' else 'clear')

                # If the card isn't lower, the player loses
                else:
                    print("Você perdeu! ")
                    print(f"A carta2: {carta02} não é menor que {carta01}!")
                    time.sleep(2)
                    os.system('cls' if os.name == 'nt' else 'clear')
                    break

        # Give the player another random card value
        carta03 = random.choice(baralho)[1]

        # Show previous cards values
        print(f"A carta anterior era: {carta02}\nE a primeira era: {carta01}")

        # Ask if the next card will be inside or outside
        InsideOrOutside = input(f"Inside or outside? ('F' forfeit and collect ${betmulti}): ").lower()
        os.system('cls' if os.name == 'nt' else 'clear')

        # Checks the players choice
        match InsideOrOutside:
            case "f":
                # If the player chooses to forfeit, collect his current reward
                money += betmulti
                print(f"Current: {money}")
                break

            case "inside":
                # Checks if the first card is lower than the second card
                if carta01 < carta02:

                    # Checks if the third card is between the first and second cards
                    if carta01 <= carta03 <= carta02:
                        print(f"a carta {carta03} está entre {carta02} e a carta {carta01}")
                        print("Você ganhou!")

                        # Add the reward to bet multiplier
                        betmulti += bet

                    # If the card isn't between them, the player loses
                    else:
                        print("Você perdeu!")
                        print(f"a carta {carta03} não está entre {carta02} e a carta {carta01}")
                        break

                # Checks if the first card is greater than the second card
                if carta01 > carta02:

                    # Checks if the third card is between the first and second cards
                    if carta02 >= carta03 >= carta01:
                        print(f"a carta {carta03} está entre {carta01} e a carta {carta02}")
                        print("Você ganhou!")

                        # Add the reward to bet multiplier
                        betmulti += bet

                    # If the card isn't between them, the player loses
                    else:
                        print("Você perdeu!")
                        print(f"a carta {carta03} não está entre {carta02} e a carta {carta01}")
                        break

                time.sleep(2)
                os.system('cls' if os.name == 'nt' else 'clear')

            case "outside":
                # Checks if the first card is greater than the second card
                if carta01 > carta02:

                    # Checks if the third card is between the first and second cards
                    if carta02 <= carta03 <= carta01:
                        print("Você perdeu!")
                        print(f"a carta {carta03} está entre {carta02} e a carta {carta01}")
                        break

                    # If the card isn't between them, the player wins
                    else:
                        print(f"a carta {carta03} não está entre {carta01} e a carta {carta02}")
                        print("Você ganhou!")

                        # Add the reward to bet multiplier
                        betmulti += bet

                # Checks if the first card is lower than the second card
                if carta01 < carta02:

                    # Checks if the third card is between the first and second cards
                    if carta02 >= carta03 >= carta01:
                        print("Você perdeu!")
                        print(f"a carta {carta03} está entre {carta02} e a carta {carta01}")
                        break

                    # If the card isn't between them, the player wins
                    else:
                        print(f"a carta {carta03} não está entre {carta01} e a carta {carta02}")
                        print("Você ganhou!")

                        # Add the reward to bet multiplier
                        betmulti += bet

            case _:
                # Invalid user input
                print("Resposta Invalida!")
                time.sleep(1)

        # Choose a random card suit
        carta04 = random.choice(baralho)[2]
        os.system('cls' if os.name == 'nt' else 'clear')

        # Ask the player to guess the card suit
        suit = input(f"Enter a suit (Copas, Ouros, Paus, Espadas or 'F' forfeit and collect ${betmulti}): ").lower()

        # Checks the players choice
        match suit:
            case "copas":
                # Checks if the chosen suit is correct
                if suit == carta04:
                    # Multiply the reward by 5
                    betmulti = betmulti*5
                    print(f"Você ganhou e recebeu: ${betmulti}")

                    # Add the reward to users money
                    money += betmulti

                # If the suit is wrong, the player loses
                else:
                    print("You lose!")
                    break

            case "ouros":
                # Checks if the chosen suit is correct
                if suit == carta04:
                    # Multiply the reward by 5
                    betmulti = betmulti*5
                    print(f"Você ganhou e recebeu: ${betmulti}")

                    # Add the reward to users money
                    money += betmulti

                # If the suit is wrong, the player loses
                else:
                    print("You lose!")
                    break

            case "paus":
                # Checks if the chosen suit is correct
                if suit == carta04:
                    # Multiply the reward by 5
                    betmulti = betmulti*5
                    print(f"Você ganhou e recebeu: ${betmulti}")

                    # Add the reward to users money
                    money += betmulti

                # If the suit is wrong, the player loses
                else:
                    print("You lose!")
                    break

            case "espadas":
                # Checks if the chosen suit is correct
                if suit == carta04:
                    # Multiply the reward by 5
                    betmulti = betmulti*5
                    print(f"Você ganhou e recebeu: ${betmulti}")

                    # Add the reward to users money
                    money += betmulti

                # If the suit is wrong, the player loses
                else:
                    print("You lose!")
                    break

            case "f":
                # If the player chooses to forfeit, collect his current reward
                money += betmulti
                print(f"Current: {money}")
                break

            case _:
                # Invalid user input
                print("Escolha invalida!")
                continue

        time.sleep(2)
        os.system('cls' if os.name == 'nt' else 'clear')


# Runs the code
if __name__ == "__main__":
    RideTheBus(100)