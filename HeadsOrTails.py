def HeadsOrTails(money):
    import random
    import time
    import os

    os.system('cls' if os.name == 'nt' else 'clear')
    while money > 0:
        print("****** Python CoinFlip ******")
        print(f"Current: {money}$")
        bet = input("Enter your bet (Q to exit!): ").lower()
        if bet == "q":
            break
        os.system('cls' if os.name == 'nt' else 'clear')
        if not bet.isdigit():
            print("Bet must be a digit!")
            time.sleep(1)
            os.system('cls' if os.name == 'nt' else 'clear')
            continue
        bet = int(bet)
        if bet > money:
            print("Insuficient founds.")
            time.sleep(1)
            os.system('cls' if os.name == 'nt' else 'clear')
            continue
        if bet <= 0:
            print("Bet must be Greater than zero!")
            time.sleep(1)
            os.system('cls' if os.name == 'nt' else 'clear')
            continue
        money -= bet

        escolhaTails = input("Heads(H) or Tails(T)?: ").lower()
        match escolhaTails:
            case "heads" | "h":
                escolhaUser = "h"
            case "tails" | "t":
                escolhaUser = "t"
            case _:
                print("Escolha invalida!")
                continue
        os.system('cls' if os.name == 'nt' else 'clear')
        Options = ["h", "t"]
        print("Jogando a moeda")
        time.sleep(1)
        os.system('cls' if os.name == 'nt' else 'clear')
        print("Jogando a moeda.")
        time.sleep(1)
        os.system('cls' if os.name == 'nt' else 'clear')  
        print("Jogando a moeda..")
        time.sleep(1)
        os.system('cls' if os.name == 'nt' else 'clear')  
        print("Jogando a moeda...")
        time.sleep(1)
        os.system('cls' if os.name == 'nt' else 'clear')        
        EscolhaAleatoria = random.choice(Options)
        if EscolhaAleatoria == escolhaUser:
            print("You win! 🟢")
            print(f"{bet*2}$ was added to your acount.")
            money += bet*2
            time.sleep(1)
            os.system('cls' if os.name == 'nt' else 'clear') 
        else:
            print("You lose! 🔴")
            print(f"-{bet}")
            time.sleep(1)
            os.system('cls' if os.name == 'nt' else 'clear') 

if __name__ == "__main__":
    HeadsOrTails(100)