
if __name__ == "__main___":
    print("Hello, World!")

    input_string = int(input("Enter a grade level: "))

    if input_string >= 1 and input_string <= 5:
        print("You are in elementary school.")
    elif input_string >= 6 and input_string <= 8:
        print("You are in middle school.")
    elif input_string >= 9 and input_string <= 12:
        print("You are in high school.")
    elif input_string >= 13 and input_string <= 16:
        print("You are in college.")
    else:
        print("You are beyond college.")
