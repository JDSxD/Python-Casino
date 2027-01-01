# import(s)
from Slot import *
from BlackJack import *
from HeadsOrTails import *
from ridethebus import *

# Don't gamble PLS. I DO NOT SUPORT GAMBLING!

# Main
def main():
    while True:
        # show the choices
        print("""
        Unemployed GAYmes
********************************
*       1. Slot Machine        *
*       2. BlackJack/21        *
*       3. Heads or tails      *
*       4. Ride the bus        *
*       5. Exit                *
********************************""")
        
        # ask user input
        escolha = input("Qual sera a sua escolha?: ")
        
        # user input cases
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

# Run the code
if __name__ == "__main__":
    main()