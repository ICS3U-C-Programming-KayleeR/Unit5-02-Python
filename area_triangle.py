#!/usr/bin/env python3
# Created By: Kaylee R
# Date: 04, 12, 2026
# This program uses a function with
# parameters to calculate the area of a triangle


def calc_area(base, height):
    # calculate the area of the triangle
    area = base * height / 2

    # display the area
    print("The area of the triangle is: {}".format(area))


def main():
    # get the base and height from the user
    user_base = input("Enter the base of the triangle: ")
    user_height = input("Enter the height of the triangle: ")

    # cast the input into integers
    try:
        base_int = int(user_base)
        height_int = int(user_height)

        # eliminate negative numbers
        if base_int < 0 or height_int < 0:
            print("Integer inputs must be positive")
        else:
            # call function
            calc_area(base_int, height_int)

    except:
        print("Number inputs must be integers")


if __name__ == "__main__":
    main()
