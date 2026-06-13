# Instructions:
# Create a small CLI app that converts angles between radians and degrees.
# The program should accept a single numeric angle and a flag indicating the
# conversion direction (--toDegrees to convert radians -> degrees, --toRadians to
# convert degrees -> radians). Print the converted value rounded to 4 decimal places.

import argparse
from math import pi

def main():
    # Create the command-line parser
    parser = argparse.ArgumentParser(description="Basic angle converter")

    # Required value: the angle number the user wants to convert
    parser.add_argument("angle", type=float, help="The angle to convert")

    # Optional flag: convert from radians to degrees
    parser.add_argument("-d", "--toDegrees", action="store_true", help="Convert radians to degrees")

    # Optional flag: convert from degrees to radians
    parser.add_argument("-r", "--toRadians", action="store_true", help="Convert degrees to radians")

    # Read the values and flags provided by the user
    args = parser.parse_args()

    # Formula to convert degrees to radians
    degToRadians = ((args.angle * pi) / 180)

    # Formula to convert radians to degrees
    radToDegree = ((args.angle * 180) / pi)

    if args.toDegrees:
        print(f"RESULT | Conversion of {args.angle} rads is: {round(radToDegree, 4)}°")
    elif args.toRadians:
        print(f"RESULT | Conversion of {args.angle} degrees is: {round(degToRadians, 4)} rads")
    else:
        # Show a helpful message if no valid option was used
        print("WARNING | You must select an option (--toDegrees (-d) or --toRadians (-r))")


if __name__ == "__main__":
    main()