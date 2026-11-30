import math

def main():
    print("Shape Area Calculator version 0.1 (c) 2005 Mitchell Sample Output, Inc.")

    dont_stop = True

    while dont_stop:

        print("\n-=-=-=-=-=-=-=-=-=-=-=-=-=-=-\n")

        print("""1) Triangle
        2) Rectangle
        3) Square
        4) Circle
        5) Quit""")
        choice = int(input("Which Shape: "))
        print()
        if choice == 1: # triangle
            base = float(input("Base: "))
            height = float(input("Height: "))
            area = area_triangle(base, height)
        elif choice == 2: # rectangle
            length = float(input("Length: "))
            width = float(input("Width: "))
            area = area_rectangle(length, width)
        elif choice == 3: # square
            side_length = float(input("Side Length: "))
            area = area_square(side_length)
        elif choice == 4: # circle
            radius = int(input("Radius: "))
            area = area_circle(radius)
        elif choice == 5: #goodbye
            print("Goodbye.")
            break

        print()
        print(f"The area is {area}")

def area_circle(radius: int) -> float:
    a = math.pi * radius ** 2
    return(a)

def area_rectangle(length: float, width: float) -> float:
    a = length * width
    return(a)

def area_square(side: float) -> float:
    a = side ** 2
    return(a)

def area_triangle(base: float, height: float) -> float:
    a = base * height * 0.5
    return(a)


if __name__ == "__main__":
    main()
