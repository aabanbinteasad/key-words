print("\n This is a break example.")
print("\n The break statement terminates the current loop & resumes execution at the next statement. \n")

a = input("Enter a word: ")
for i in a:
    if i == 'A':
        print("Found an 'a'!")
        break

    else:
        print("A not found yet.")