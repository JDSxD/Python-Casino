from Slot import *
from BlackJack import *
from HeadsOrTails import *
from ridethebus import *

# Don't gamble PLS. I DO NOT SUPORT GAMBLING!

def main():
    while True:
        print("""
        Unemployed GAYmes
********************************
*       1. Slot Machine        *
*       2. BlackJack/21        *
*       3. Heads or tails      *
*       4. Ride the bus        *
*       5. Exit                *
********************************""")
        escolha = input("Qual sera a sua escolha?: ")
        match escolha:
            case "1":
                Slot(100)
            case "2":
                BlackJack(100)
            case "3":
                HeadsOrTails(100)
            case "4":
                RideTheBus(100)                
            case "5":
                print("Bye!")
                break
            case _:
                print("Escolha invalida!")

if __name__ == "__main__":
    main()