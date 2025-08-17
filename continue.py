print("\n This is a continue example.\n")
print("The continue statement skips the current iteration and continues with the next one.\n")

var = 10
while var > 0:
    var = var - 1
    if var == 5:
        continue

    print("\n Current variable value: ", var)
    print("\n Good Bye! \n")