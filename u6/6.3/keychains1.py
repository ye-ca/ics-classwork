def main():
    keychain = 0
    keychain_price = 10


    print("Ye olde Keychain Shoppe")
    
    interacting = True
    while interacting:
        print()
        print("1. Add Keychains to Order")
        print("2. Remove Keychains from Order")
        print("3. View Current Order")
        print("4. Checkout\n")

        choice = int(input("Please enter your choice: "))
        print()

        if choice == 1:
            add_keychains()
        elif choice == 2:
            remove_keychains()
        elif choice == 3:
            view_order()
        elif choice == 4:
            checkout()
        else:
            print("error, wrong input")


def add_keychains(keychains:int) -> int:

def remove_keychains(keychains_removed:int) -> int:

def view_order(keychains:int, keychain_price:int) -> int:

def checkout(keychains:int, keychain_price:int) -> None:



if __name__ == "__main__":
    main()

