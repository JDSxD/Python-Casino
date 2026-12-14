def Slot(money):
    import random
    import time
    import os

    os.system('cls' if os.name == 'nt' else 'clear')
    while money > 0:
        print("""
        Python Slots
********************************
*       1. Play                *
*       2. exit                *
********************************""")
        escolhaSlots = input("Escolha: ")
        os.system('cls' if os.name == 'nt' else 'clear')
        match escolhaSlots:
            case "1":
                # Play
                print(f"********************************")
                print(f"*        Python Slots 🎰       *")
                print(f"*   Symbols: 🍓, 🍉, 🔔, 7️⃣     *")
                print(f"*   Current: {money} $             *")
                print(f"********************************")
                symbols = ["🍓", "🍉", "🔔", "7️⃣"]
                bet = input("Enter your bet: ")
                os.system('cls' if os.name == 'nt' else 'clear')
                
                if not bet.isdigit():
                    print("Your bet must be a digit!")
                    time.sleep(1)
                    os.system('cls' if os.name == 'nt' else 'clear')
                    continue
                bet = int(bet)
                if bet > money:
                    print("Insuficient founds")
                    time.sleep(1)
                    os.system('cls' if os.name == 'nt' else 'clear')
                    continue
                if bet <= 0:
                    print("Bet must be greater then zero.")
                    time.sleep(1)
                    os.system('cls' if os.name == 'nt' else 'clear')                    
                money -= bet

                s1, s2, s3 = random.choice(symbols), random.choice(symbols), random.choice(symbols)

                print("Spining the wheel...")
                time.sleep(1)
                os.system('cls' if os.name == 'nt' else 'clear')

                print(f"****************************")
                print(f"|  {s1}  |  {s2}  |  {s3}  |")
                print(f"****************************")
                if s1 == "🍓" and s2 == "🍓" and s3 == "🍓":
                    money += bet*2
                    print("Jackpot, bet multiplyed by 2 was added to your money 🟢")
                elif s1 == "🍉" and s2 == "🍉" and s3 == "🍉":
                    money += bet*5     
                    print("Jackpot, bet multiplyed by 5 was added to your money 🟢")
                elif s1 == "🔔" and s2 == "🔔" and s3 == "🔔":
                    money += bet*10
                    print("Jackpot, bet multiplyed by 10 was added to your money 🟢")                                    
                elif s1 == "7️⃣" and s2 == "7️⃣" and s3 == "7️⃣":
                    money += bet*20
                    print("Jackpot, bet multiplyed by 20 was added to your money 🟢")
                else:
                    print("You lose! 🔴") 
                time.sleep(2)  
                os.system('cls' if os.name == 'nt' else 'clear')

            case "2":
                break

if __name__ == "__main__":
    Slot(100)