from Slot import *
# from BlackJack import *
# from HeadsOrTails import *

def main():
    while True:
        print("""
        Unemployed GAYmes
********************************
*       1. Slot Machine        *
*       2. BlackJack/21        *
*       3. Heads or tails      *
*       4. Exit                *
********************************""")
        escolha = input("Qual sera a sua escolha?: ")
        match escolha:
            case "1":
                Slot(100)
            case "2":
                print("21")
            case "3":
                print("Heads/tails")
            case "4":
                break
            case _:
                print("Escolha invalida!")

if __name__ == "__main__":
    main()