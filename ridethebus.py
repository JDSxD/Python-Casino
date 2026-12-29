def RideTheBus(money):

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

    for naipe, valores in cartas.items():
        for carta, valor in valores.items():
            baralho.append((carta, valor, naipe))

    import random
    import time
    import os

    while money > 0:
        betmulti = 0
        print(f"Current: {money}")
        bet = input("Enter your bet (Q para sair): ").lower()
        if bet == "q":
            print("bye")
            break
        os.system('cls' if os.name == 'nt' else 'clear')
        if not bet.isdigit():
            print("Bet must be a digit! ")
            continue
        bet = int(bet)
        if bet > money:
            print("Insuficient founds! ")
            continue
        if bet <= 0:
            print("Bet must be greather than 0! ")
            continue
        money -= bet

        # Os jogos começam!
        carta01 = random.choice(baralho)[1]
        RedOrBlack = random.choice(["red", "black"])

        UserRedOrBlack = input(f"Red or Black? ('F' forfeit and collect ${bet}): ").lower()
        os.system('cls' if os.name == 'nt' else 'clear')

        while UserRedOrBlack not in ["red", "black", "f"]:
            UserRedOrBlack = input(f"Red or Black? ('F' forfeit and collect ${bet}): ").lower()
            os.system('cls' if os.name == 'nt' else 'clear')

        if UserRedOrBlack == 'f':
            money += bet
            print("bye")
            time.sleep(2)
            os.system('cls' if os.name == 'nt' else 'clear')
            break

        if UserRedOrBlack == RedOrBlack:
            print("Você venceu essa!")
            print(f"Cor: {RedOrBlack}, sua escolha: {UserRedOrBlack}")
            betmulti += bet * 2
            time.sleep(2)
            os.system('cls' if os.name == 'nt' else 'clear')
        else:
            print("Você perdeu! ")
            print(f"Cor: {RedOrBlack}, sua escolha: {UserRedOrBlack}")
            time.sleep(2)
            os.system('cls' if os.name == 'nt' else 'clear')
            break

        print(f"Valor da carta anterior: {carta01}")
        carta02 = random.choice(baralho)[1]
        HigherOrlower = input(f"Higher or lower? ('F' forfeit and collect ${betmulti}): ").lower()
        os.system('cls' if os.name == 'nt' else 'clear')

        while HigherOrlower not in ["higher", "lower", "f"]:
            HigherOrlower = input(f"Higher or lower? ('F' forfeit and collect ${betmulti}): ").lower()
            os.system('cls' if os.name == 'nt' else 'clear')
        
        if HigherOrlower == 'f':
            money += betmulti
            print("bye")
            time.sleep(2)
            os.system('cls' if os.name == 'nt' else 'clear')
            break
        
        match HigherOrlower:
            case "higher":
                if carta02 >= carta01:
                    print("Você venceu essa!")
                    print(f"A carta2: {carta02} é maior que {carta01}!")
                    betmulti += bet
                    time.sleep(2)
                    os.system('cls' if os.name == 'nt' else 'clear')
                else:
                    print("Você perdeu! ")
                    print(f"A carta2: {carta02} não é maior que {carta01}!")
                    time.sleep(2)
                    os.system('cls' if os.name == 'nt' else 'clear')
                    break
            
            case "lower":
                if carta02 <= carta01:
                    print("Você venceu essa!")
                    print(f"A carta2: {carta02} é menor que {carta01}!")
                    betmulti += bet
                    time.sleep(2)
                    os.system('cls' if os.name == 'nt' else 'clear')
                else:
                    print("Você perdeu! ")
                    print(f"A carta2: {carta02} não é menor que {carta01}!")
                    time.sleep(2)
                    os.system('cls' if os.name == 'nt' else 'clear')
                    break
        
        carta03 = random.choice(baralho)[1]
        print(f"A carta anterior era: {carta02}\nE a primeira era: {carta01}")

        InsideOrOutside = input(f"Inside or outside? ('F' forfeit and collect ${betmulti}): ").lower()
        os.system('cls' if os.name == 'nt' else 'clear')
        
        match InsideOrOutside:
            case "f":
                money += betmulti
                print(f"Current: {money}")
                break
            case "inside":
                if carta01 < carta02:
                    if carta01 <= carta03 <= carta02:
                        print(f"a carta {carta03} está entre {carta02} e a carta {carta01}")
                        print("Você ganhou!")
                        betmulti += bet
                    else:
                        print("Você perdeu!")
                        print(f"a carta {carta03} não está entre {carta02} e a carta {carta01}")
                        break
                if carta01 > carta02:
                    if carta02 >= carta03 >= carta01: 
                        print(f"a carta {carta03} está entre {carta01} e a carta {carta02}")
                        print("Você ganhou!")
                        betmulti += bet
                    else:
                        print("Você perdeu!")
                        print(f"a carta {carta03} não está entre {carta02} e a carta {carta01}")
                        break
                time.sleep(2)
                os.system('cls' if os.name == 'nt' else 'clear')
            
            case "outside":
                if carta01 > carta02:
                    if carta02 <= carta03 <= carta01:
                        print("Você perdeu!")
                        print(f"a carta {carta03} está entre {carta02} e a carta {carta01}")
                        break
                    else:
                        print(f"a carta {carta03} não está entre {carta01} e a carta {carta02}")
                        print("Você ganhou!")
                        betmulti += bet
                if carta01 < carta02:
                    if carta02 >= carta03 >= carta01: 
                        print("Você perdeu!")
                        print(f"a carta {carta03} está entre {carta02} e a carta {carta01}")
                        break
                    else:
                        print(f"a carta {carta03} não está entre {carta01} e a carta {carta02}")
                        print("Você ganhou!")
                        betmulti += bet
            case _:
                print("Resposta Invalida!")
                time.sleep(1)
        
        carta04 = random.choice(baralho)[2]
        os.system('cls' if os.name == 'nt' else 'clear')
        
        suit = input(f"Enter a suit (Copas, Ouros, Paus, Espadas or 'F' forfeit and collect ${betmulti}): ").lower()
        
        match suit:
            case "copas":
                if suit == carta04:
                    betmulti = betmulti*5
                    print(f"Você ganhou e recebeu: ${betmulti}")
                    money += betmulti
                else:
                    print("You lose!")
                    break
            
            case "ouros":
                if suit == carta04:
                    betmulti = betmulti*5
                    print(f"Você ganhou e recebeu: ${betmulti}")
                    money += betmulti 
                else:
                    print("You lose!")
                    break                   
            
            case "paus":
                if suit == carta04:
                    betmulti = betmulti*5
                    print(f"Você ganhou e recebeu: ${betmulti}")
                    money += betmulti 
                else:
                    print("You lose!")
                    break                                       
            
            case "espadas":
                if suit == carta04:
                    betmulti = betmulti*5
                    print(f"Você ganhou e recebeu: ${betmulti}")
                    money += betmulti 
                else:
                    print("You lose!")
                    break                                       
            
            case "f":
                money += betmulti
                print(f"Current: {money}")
                break
            
            case _:
                print("Escolha invalida!")
                continue

        time.sleep(2)
        os.system('cls' if os.name == 'nt' else 'clear')
        
if __name__ == "__main__":
    RideTheBus(100)