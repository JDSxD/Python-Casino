def BlackJack(money):
    import os
    import time
    import random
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

    for naipe, valores in cartas.items():
        for carta, valor in valores.items():
            baralho.append((carta, valor, naipe))

    valorPlayer = 0
    valorDealer = 0
    
    while money > 0:
        os.system('cls' if os.name == 'nt' else 'clear')
        print("***** Python BlackJack *****")
        print(f"Current: {money}$")
        bet = input("Enter Your bet (Q to quit): ").lower()

        if bet == "q":
            break
        os.system('cls' if os.name == 'nt' else 'clear')
        if not bet.isdigit():
            print("Your bet must be a number!")
            time.sleep(1)
            os.system('cls' if os.name == 'nt' else 'clear')
            continue

        bet = int(bet)

        if bet > money:
            print("Insuficient Founds")
            time.sleep(1)
            os.system('cls' if os.name == 'nt' else 'clear') 
            continue    
        if bet <= 0:
            print("Bet must be greater than zero")
            time.sleep(1)
            os.system('cls' if os.name == 'nt' else 'clear')
            continue
        money -= bet

        # Começa os jogos!
        valorDealer += random.choice(baralho)[1]
        valorPlayer += random.choice(baralho)[1]
        valorPlayer += random.choice(baralho)[1]
        print(f"Dealer: {valorDealer}+?")
        print(f"---------------")
        print(f"You: {valorPlayer}")
        if valorPlayer > 21:
            print("You Lose! 🔴")
            time.sleep(1)  
        while True:
            EscolhaUser = input("Hit(H) or Stand(S): ").lower()
            os.system('cls' if os.name == 'nt' else 'clear')
            match EscolhaUser:
                case "hit" | "h":
                    valorPlayer += random.choice(baralho)[1]
                    print(f"Dealer:{valorDealer}")
                    print(f"---------------")
                    print(f"You:{valorPlayer}")                    
                    time.sleep(2)
                    if valorPlayer > 21:
                        os.system('cls' if os.name == 'nt' else 'clear')
                        print("You Lose! 🔴")
                        time.sleep(1)    
                        valorDealer = 0
                        valorPlayer = 0  
                        os.system('cls' if os.name == 'nt' else 'clear')                      
                        break 
                    if valorPlayer == 21:
                        os.system('cls' if os.name == 'nt' else 'clear')
                        print("You win! 🟢")
                        print(f"{bet*2}$ was added to your acount!")
                        time.sleep(1)
                        os.system('cls' if os.name == 'nt' else 'clear')
                        money += bet*2 
                        valorDealer = 0
                        valorPlayer = 0                        
                        break                  
                    continue               
                case "stand" | "s":
                    valorDealer += random.choice(baralho)[1]
                    print(f"Dealer:{valorDealer}")
                    print(f"---------------")
                    print(f"You:{valorPlayer}")
                    time.sleep(2)
                    while valorPlayer > valorDealer:
                        if valorPlayer > valorDealer:                        
                            valorDealer += random.choice(baralho)[1]
                            os.system('cls' if os.name == 'nt' else 'clear')
                            print(f"Dealer:{valorDealer}")
                            print(f"---------------")
                            print(f"You:{valorPlayer}")
                            time.sleep(2)
                            os.system('cls' if os.name == 'nt' else 'clear')               
                            if valorDealer > 21:
                                break
                            if valorDealer == 21:
                                break

                    if valorDealer > valorPlayer:
                        if valorDealer > 21:
                            os.system('cls' if os.name == 'nt' else 'clear')
                            print("You win! 🟢")
                            print(f"{bet*2}$ was added to your acount!")
                            time.sleep(1)
                            os.system('cls' if os.name == 'nt' else 'clear')
                            money += bet*2  
                            valorDealer = 0
                            valorPlayer = 0                            
                            break    
                        else:                  
                            os.system('cls' if os.name == 'nt' else 'clear')
                            print("You lose 🔴")
                            time.sleep(1)
                            os.system('cls' if os.name == 'nt' else 'clear')
                            valorDealer = 0
                            valorPlayer = 0                            
                            break

                    if valorDealer == valorPlayer:
                        os.system('cls' if os.name == 'nt' else 'clear')
                        print("Tie ⁉️")
                        time.sleep(1)
                        os.system('cls' if os.name == 'nt' else 'clear')  
                        valorDealer = 0
                        valorPlayer = 0                        
                        break                  
                    else:
                        os.system('cls' if os.name == 'nt' else 'clear')
                        print("You win! 🟢")
                        print(f"{bet*2}$ was added to your acount!")
                        time.sleep(1)
                        os.system('cls' if os.name == 'nt' else 'clear')
                        money += bet*2
                        valorDealer = 0
                        valorPlayer = 0
                        break

if __name__ == "__main__":
    BlackJack(100)